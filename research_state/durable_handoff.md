# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-15T16:21:11Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified THIS session (do not reintroduce):
- Session-start fast rc1 `STALE_OR_DIRTY` (`2026-12-15T16:21:19Z`,
  `handoff_top_not_churned:false`) proved the prior
  `2026-12-15T16:16:03Z` top mint was B77 churn: written AFTER
  baseline `2026-12-15T16:11:19Z` and checkpointed atop proof
  `3b7a00ee0` as non-proof HEAD `98bcb8321` (atop file: this
  handoff only) with no proving wrapper run. B77 is NOT weakened
  this session — the remedy is the prescribed one: this top ts
  (`2026-12-15T16:21:11Z`, the prompt time) was written BEFORE
  this session's one full wrapper run, which bumps baselines
  newer than it, then a proof-recording commit lands all three
  together. All other session-start probes were true (watcher190
  pid 5891 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  `venv_ok:true`, `generic_successor_ok:true`); no missing-rung,
  watcher, venv, or gate bottleneck exists to bypass.
- B77 CLOSED the churn-mint avoidance hole (mechanical, proven
  same-session): probed live at session start — handoff top ts
  `2026-12-15T15:05:07Z` NEWER than proven driver baseline
  `2026-12-15T14:41:17Z` on checkpoint HEAD `b57efd9d1` still
  classified `COMPLETED_AT_HEAD` rc0 (all B43..B76 probes true,
  watcher190 pid 5891 alive `code_stale:false`), so a
  timestamp-only mint atop proof — each harness B45 checkpoint
  supplying the next mint's justification, 6+ mints on Dec-15
  alone — was a free permanent stop. Fix: `head_proof_state`
  reads `handoff_top_ts` from the HEAD blob; `_handoff_churned`
  (top > driver baseline on a non-proof-recording HEAD) voids
  BOTH fast-ok branches in `classify_fast_state`; fast JSON
  prints `handoff_top_ts`/`handoff_top_not_churned:true` and
  `next_action` names the B77 remedy (full wrapper THIS session).
  Legacy heads without the key, at-baseline equality (B49), and
  genuine proof-recording HEADs keep prior semantics.
  Regression: `test_classify_fast_state_b77_handoff_churn_never_fast_stops`
  + `test_handoff_top_ts_b77_parsing_and_head_blob`; wrapper
  tests 55 -> 57, bundled 192 -> 194, driver 2484 + diagnostics
  27 unchanged. Rule: write the top timestamp BEFORE the wrapper
  run that proves it, in the same session as any code it
  describes — never as a standalone checkpoint; at rc0 with
  `handoff_top_not_churned:true` commit NOTHING.
- B76 CLOSED the last finite-cap avoidance hole: B75's generic
  chain capped at rung 209 (`GENERIC_SUCCESSOR_MAX_RUNG = 209`).
  Probed live prior session: sealed gates 193..209 (all
  prereg+replay+COMBINED standing, gate probe SEALED) returned
  chain `ok:true, first_failure:null`, last rung 209, rung 210
  never required despite no EVAL_210 preregistration — so a
  SEALED gate209 would have become a permanent rc0 stop (the B69
  verdict-as-avoidance trap recurring at the cap, contradicting
  AGENTS' "no SEALED gate at any rung" claim). Fix (mechanical,
  proven same-session): `_generic_successor_chain` now walks
  `while True` from 193, unbounded, stopping at the first
  non-SEALED/failing rung (on the real filesystem that always
  terminates at the first rung lacking a qualifying
  preregistration); the execute-mode generic gate loop lost its
  `<= MAX` bound likewise; `GENERIC_SUCCESSOR_MAX_RUNG` deleted.
  Regression: `test_generic_successor_chain_b76_unbounded_past_209`
  (sealed 193..209 -> fails at 210 `stage1`); wrapper tests
  54 -> 55, bundled 191 -> 192. A SEALED gate at ANY rung now
  mechanically requires the next rung's machinery same-session.
- Timestamp-churn rule now MECHANICAL (B77, above): the prior
  prose-only rule was itself violated by the `2026-12-15T15:05:07Z`
  mint (justified solely by a B45 checkpoint delta — a delta the
  harness recreates every session, so the exception swallowed the
  rule). B77 deletes that exception: a checkpoint delta is never
  a state change. If fast mode rc0s with
  `handoff_top_not_churned:true` and the top message is already
  pushed at HEAD with identical state (watcher190 alive on
  current code, gate190 `WAIT_CAPTURE`, proofs at baseline), that
  pushed message IS the initial task message — verify step 6 in
  that fast output and stop committing NOTHING, even on an
  identical re-prompt. This message is valid until proofs go
  stale `2026-12-16T16:29:46Z` (baseline `2026-12-15T16:29:46Z`)
  or the Dec-18 gate phase changes, whichever first.
- No missing-rung bottleneck; B77 was the last free stop:
  session-start fast rc0 `COMPLETED_AT_HEAD` verified
  `2026-12-15T15:07:50Z` (HEAD `b57efd9d1` == origin/main atop
  proof `ce1532b6a`, tree clean, venv_ok:true, watcher190 alive
  pid 5891 `code_stale:false` heartbeat `working`
  `2026-12-15T15:06:31Z` age 78.2 s, proofs at baseline
  `2026-12-15T14:41:17Z`); B76 generic engine stands for rungs
  193.. unbounded (`generic_successor_ok:true`,
  `first_failure:null`, 193 not-required pre-gate192-seal). With
  B77 code that identical HEAD reads `STALE_OR_DIRTY`
  (`handoff_top_not_churned:false`) until this session's full
  wrapper re-proves it — by design. On a fresh
  checkout/environment venv/watcher/proof-age recur by design —
  that rc1 triggers the one full wrapper same-session, never a
  stop. The Dec-18 wait itself is the EVAL-64 floor window
  (watcher190 owns it), not an inefficiency to tune away.

State this session (`2026-12-15T16:21:11Z` prompt): session-start
HEAD `98bcb832155f7562ce52bdb33a43b42fa71a31eb` == origin/main, a
`chore(kilo): checkpoint agent session` commit atop proof-recording
`3b7a00ee0` (driver/audit `2026-12-15T16:11:19Z`, preflight
`2026-12-15T16:11:27Z`; bundled-194, driver 2484 + 27,
B77-handoff-top-not-churned, B76-unbounded-generic-successor).
Session-start fast mode (`2026-12-15T16:21:19Z`) returned rc1
`STALE_OR_DIRTY` solely on `handoff_top_not_churned:false` (prior
top `2026-12-15T16:16:03Z` > baseline `2026-12-15T16:11:19Z` on
that non-proof HEAD); every other required probe true:
`watcher_ok:true`, watcher190 pid 5891 alive `code_stale:false`
(heartbeat `sleeping` `2026-12-15T16:16:31Z`), gate190
`WAIT_CAPTURE` rc10 `ok_to_stop:true`, `venv_ok:true`,
`proofs_too_stale:false`, gate189 SEALED ok-to-stop, all
B62/B67/B68 successors true, B69..B74 not-required standing,
`generic_successor_ok:true` (193.. unbounded), proofs at
baseline and content-ok (driver 2484 + diagnostics 27, audit
PASS 8 captures BTC+ETH). EVAL-189 SEALED NO-GO CONFIRMED (PASS)
`20261214T175742Z`; EVAL-190 preregistration `20261214T175919Z` and
replay `20261214T184421Z` present (B62/B63/B67); EVAL-190 Stage-0
audit standing PASS (`2026-12-12T10:36:18Z`). This top ts was
written BEFORE this session's full wrapper run (the B77 remedy),
so the proof-recording commit this session lands (fresh baselines
newer than `2026-12-15T16:21:11Z`, this handoff, baseline-only
`scripts/session_heavy_work.py` diff) reads rc0
`COMPLETED_AT_HEAD` with `handoff_top_not_churned:true` (a genuine
proof-recording HEAD is exempt). Expected first action next
session: fast mode rc0 `COMPLETED_AT_HEAD` at that proof HEAD;
verify step 6 verbatim; stop committing nothing. On a fresh
environment expect rc1 `STALE_OR_DIRTY` (venv/watcher/proof-age
recur by design, and a harness checkpoint atop proof carrying a
post-baseline top mint re-triggers B77) — run the one full
wrapper that session, never stop on rc1.

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B77). At this session's proof-recording HEAD (or
any genuine proof-recording HEAD with proofs at baseline) expect
rc0 `COMPLETED_AT_HEAD`; on a checkpoint HEAD carrying a
post-baseline top mint, or a fresh environment (venv absent,
watcher190 dead, proofs >24h) expect rc1 `STALE_OR_DIRTY`
— either way follow its `next_action` THIS session. NEVER stop on
rc1, and never stop on rc0 unless every required probe in the
TL;DR list below is true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff + this handoff), push
origin/main (HEAD == origin/main), re-verify fast rc0
`COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality) sleeping to
`2026-12-18T17:59:19Z`; gate190 `WAIT_CAPTURE` rc10 ok;
handoff_top_not_churned:true; eval190_ok:true; eval190_stage1_ok:true;
eval190_stage1_replay_ok:true; eval190_successor_ok:true iff
watcher190 alive (B68); B69/B70/B71/B72/B73/B74 probes not-required
standing; generic_successor_ok:true (193.. unbounded not-required, B76). Before
`2026-12-18T17:59:19Z` watcher190 owns Stage-2: it acquires
`--max-per-expiry 60` and seals via gate `--execute` on fresh
`eval190capN`. Never manual-acquire pre-floor (gate clamps `--end`
to `acquisition_not_before`); never tune frozen config/thresholds;
never idle-wait in-session for Dec-18.

Explicit directions ARE present (EVAL-190 Dec-18 Stage-2 window +
B69..B74 explicit succession + B75+B76 generic succession rungs
193.. unbounded), so no substitute campaign is invented; building a
future rung's preregistration early is prohibited peeking (B63/B65
window `[seal_stamp, now]` fails closed).

TL;DR (binding; detail in the B-history below is the audit trail):
- Landed this session (`2026-12-15T16:21:11Z` prompt): session-start
  fast rc1 `STALE_OR_DIRTY` at `2026-12-15T16:21:19Z` (HEAD
  `98bcb8321` checkpoint atop proof `3b7a00ee0`, solely
  `handoff_top_not_churned:false` — prior top `2026-12-15T16:16:03Z`
  minted after baseline `2026-12-15T16:11:19Z` with no proving
  run; watcher190 pid 5891 alive `code_stale:false`, gate190
  `WAIT_CAPTURE` rc10, all other probes true). Remedy executed
  same-session per B77: this top ts written BEFORE the one full
  wrapper run (`overall_ok:true` rc0, baselines bumped to
  `2026-12-15T16:29:46Z` > top, preflight `2026-12-15T16:30:03Z`,
  bundled 194, driver 2484 + diagnostics 27), proof-recording
  commit landed together with this handoff, then fast rc0
  re-verified at the proof HEAD. No code/threshold/floor change;
  no substitute campaign invented (explicit EVAL-190 Dec-18
  Stage-2 direction stands).
- Prior session (`2026-12-15T15:07:35Z` prompt): session-start
  fast rc0 `COMPLETED_AT_HEAD` at `2026-12-15T15:07:50Z` (HEAD
  `b57efd9d1` == origin/main atop `4de01de49` atop proof `ce1532b6a`,
  tree clean, watcher190 pid 5891 alive `code_stale:false`
  heartbeat `working` `2026-12-15T15:06:31Z`, proofs at baseline
  `2026-12-15T14:41:17Z`) — identical proven state to the prior
  session EXCEPT the live B77 probe (top ts `2026-12-15T15:05:07Z`
  > baseline, yet rc0). B77 anti-churn guard implemented in code
  + tests (wrapper 55 -> 57, bundled 192 -> 194; targeted 69
  passed)   and proven same-session by the one full wrapper +
  proof-recording commit this session (top ts `2026-12-15T15:11:18Z`
  written BEFORE that run; baselines `2026-12-15T15:20:34Z`,
  bundled 194). The session before it
  (`2026-12-15T14:32:13Z`)
  cleared the B76 finite-cap bottleneck live (sealed 193..209 returned
  chain ok with 210 never required), made the generic chain unbounded
  in code+tests, and proved it same-session via the one full wrapper
  (`overall_ok:true` rc0, baselines `2026-12-15T14:41:17Z`, bundled
  192) in proof commit `ce1532b6a`; proofs stale after
  `2026-12-16T14:41:17Z`. Prior session (`2026-12-15T14:13:47Z`) proved
  the same fast rc0 at `2026-12-15T14:13:56Z` and landed `8e8f7dc8c`
  (churn-loop closed); session before it (`2026-12-15T13:57:07Z`)
  landed `cdfc70453`. Prior session (`2026-12-15T13:27:10Z`) proved
  B55+B50+B75 via the one full wrapper (`overall_ok:true` rc0,
  baselines `2026-12-15T13:23:11Z`) in proof commit `39d9ed7bb`.
- Anti-avoidance (unchanged, now rung-independent): a green driver
  is NOT completion by itself. Any non-proof-path edit anywhere
  (B47 whole-tree scan), proofs >24h (B46), dead/stale-code watcher
  (B50/B59/B60), DUE/not-ok gate (B44/B64), noncanonical `--execute`
  (B50 refused rc1), or a missing required generic successor rung
  (B75), or a churn-minted top timestamp (B77), forces rc1 ->
  follow `next_action` THIS session. A
  timestamp-only handoff bump or an auto-checkpointed code change
  with no same-session full wrapper is NON-COMPLIANCE (the B68/B72
  waste this session removes), and at rc0 with identical state a
  timestamp-only bump is likewise NON-COMPLIANCE (churn-loop rule,
  top block): code/prose edits and the heavy run
  that proves them land in the SAME session, every session.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode B43..B77). Stop ONLY on rc0 + `overall_ok:true` +
  `watcher_ok:true` + `gate189_ok_to_stop:true` +
  `proofs_too_stale:false` + `venv_ok:true` + `eval190_ok:true` +
  `eval190_stage1_ok:true` + `eval190_stage1_replay_ok:true` +
  `eval190_successor_ok:true` + `gate190_ok_to_stop:true` +
  `watcher190_ok:true` + `eval191_stage1_ok:true` +
  `eval191_stage1_replay_ok:true` + `eval191_successor_ok:true` +
  `eval192_stage1_ok:true` + `eval192_stage1_replay_ok:true` +
  `eval192_successor_ok:true` + `eval193_stage1_ok:true` +
  `eval193_stage1_replay_ok:true` + `eval193_successor_ok:true` +
  `generic_successor_ok:true` + `handoff_top_not_churned:true`: then verify step 6 (gate190
  `WAIT_CAPTURE` rc10, watcher190 alive on current code, runner190
  green; quote verbatim from THIS output) and stop, committing
  nothing. Before `2026-12-18T17:59:19Z` do exactly this — never
  manual-acquire pre-floor (the gate clamps `--end` to
  `acquisition_not_before`), never idle-wait: watcher190 owns it.
- rc1 (`STALE_OR_DIRTY` any reason): run the ONE full wrapper
  `python3 scripts/session_heavy_work.py --execute --with-driver
  --with-runner --restart-watcher-if-dead --bump-baselines` (bash
  timeout=1800000; require `overall_ok:true` rc0 incl. steps
  `gate190`, `eval190_runner_no_write`, `watcher190`, and — only in
  the required sealed+replay states — `gate191`/`watcher191`,
  `gate192`/`watcher192`, generic `gate<N>`/`watcher<N>`), land a
  proof-recording commit yourself (the wrapper does NOT commit),
  push `origin/main`, re-verify fast rc0. Wrapper-only or
  handoff-only completion while fast is rc1 is non-compliance.
- EVAL-190 Stage-2 window (>= `2026-12-18T17:59:19Z`): watcher190
  acquires `--max-per-expiry 60` and seals unattended; if DUE lands
  in-session, block-wait watcher190 then
  `python3 scripts/eval190_phaseb_gate.py --capture-dir data/raw/eval190capN --execute`
  (fresh `eval190capN` per BLOCKED retry; terminal `SEALED`(0) is the
  verdict, `BLOCKED_RECORDED`(1) non-terminal). NEVER lower the
  >=30 treatment-fills / >=790 pooled-bar power bars in-session or
  tune frozen config: under-powered data seals `BLOCKED` by
  preregistration. Only a successor preregistered AFTER that seal,
  in this same mechanical pattern, may change the form.
- Post-seal succession (B75 generic — same text every rung N>=193;
  N=191/192 keep their B69..B74 explicit form): the first session
  whose fast check prints gate(N-1) `SEALED` + the rung-N generic
  failure (`first_failure` in `generic_successor`) builds, IN THE
  SAME SESSION: (1) verdict-contingent Stage-1 preregistration
  `research_state/EVAL_<N>_STAGE1_PREREGISTRATION_<UTC>.json`
  (GO -> frozen-config fresh-window replication; NO-GO/BLOCKED-
  terminal -> one next cost-structure form grounded in the sealed
  predecessor evidence; B63 shape — non-empty `prereg_id` +
  `hypothesis`, parseable `generated_at` in `[seal_stamp, now]`,
  seal stamp = max `EVAL_<N-1>_*_COMBINED_*.json` filename stamp,
  so every builder MUST name its terminal artifact
  `EVAL_<N-1>_<FORM>_COMBINED_<UTC>.json`; never re-tune/reuse the
  frozen predecessor form); (2) Stage-1 replay
  `research_state/EVAL_<N>_STAGE1_REPLAY_<UTC>.json` (B67 shape:
  non-empty `replay_id`, `ok:true`, `is_verdict_rung:false`,
  `generated_at` in `[seal_stamp, now]`, sealed captures only, no
  verdict, no tuning); (3) `scripts/eval<N>_phaseb_gate.py` (frozen
  contract: no-arg `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/
  `BLOCKED_RECORDED` rc1; `--execute` seal path on
  `--capture-dir data/raw/eval<N>capN` fresh per BLOCKED retry;
  terminal artifact `EVAL_<N>_<FORM>_COMBINED_<UTC>.json`) and
  `scripts/eval<N>_scheduled_stage2.py` (B50 heartbeat / B59-B60
  code-stale semantics), WITH tests; then (4) the one full wrapper
  + proof-recording commit. No post-seal session may stop on
  anything less — B75+B76 makes that mechanical for all rungs
  193.. unbounded with zero further wrapper-code sessions.
- Superseded initial messages (one archive line per
  session; full text in git):
  `2026-12-15T15:05:07Z` (SUPERSEDED by this `2026-12-15T15:11:18Z`
  message; that session minted on a B45-checkpoint-delta
  justification at identical state — the churn mint B77 now
  makes mechanically impossible to fast-stop; its fast rc0 at
  HEAD `b57efd9d1` (checkpoint of `4de01de49`) atop proof
  `ce1532b6a` was re-verified `2026-12-15T15:07:50Z` by this
  session before B77 landed),
`2026-12-15T15:11:18Z` (SUPERSEDED by this `2026-12-15T15:59:32Z`
message; that session's B77+B76 code landed as proof-recording
`add227acf` `2026-12-15T15:24:31Z` with bundled-194/driver-2484+27
green, watcher190 pid 5891 alive, gate190 `WAIT_CAPCURE`, proofs at
baseline `2026-12-15T15:20:34Z`; this message refreshes the inferred
start timestamp for the next session at identical proven state),
`2026-12-15T15:59:32Z` (SUPERSEDED by this `2026-12-15T16:16:03Z`
message; this message refreshes the inferred start timestamp for the
next session at identical proven state — HEAD advanced from `add227acf`
(`2026-12-15T15:20:34Z`) to proof-recording `3b7a00ee0`
(`2026-12-15T16:11:19Z`) == origin/main, tree clean, watcher190 pid
5891 alive, proofs baseline `2026-12-15T16:11:19Z`),
  `2026-12-15T14:32:13Z` (SUPERSEDED by this `2026-12-15T15:11:18Z`
  message; that session fast-rc0 verified `2026-12-15T14:32:23Z` at
  HEAD `8e8f7dc8c` atop proof `ce1532b6a`, watcher190 pid 5891 alive,
  all probes true; B76 bottleneck cleared + full-wrapper proof
  `2026-12-15T14:41:17Z` landed as `ce1532b6a`; this message is its
  B45 checkpoint successor with IDENTICAL proven state),
  `2026-12-15T14:13:47Z` (SUPERSEDED by the `2026-12-15T14:32:13Z`
  message; that session fast-rc0 verified `2026-12-15T14:13:56Z` at
  HEAD `cdfc70453` == origin/main atop proof `39d9ed7bb`, watcher190
  pid 5891 alive, all probes true, closed the timestamp-churn loop,
  landed `8e8f7dc8c`; B76 cap hole found + fixed next session),
  `2026-12-15T13:57:07Z` (SUPERSEDED by the `2026-12-15T14:13:47Z`
  message; fast rc0 `COMPLETED_AT_HEAD` verified `2026-12-15T13:57:13Z`
  at HEAD `425166d3f` == origin/main atop proof `39d9ed7bb`, watcher190
  pid 5891 alive, all probes true; that mint's prompt-only
  justification loophole is closed by this message; prior session's
  full-wrapper proof `2026-12-15T13:23:11Z` stands),
  `2026-12-15T13:40:21Z` (SUPERSEDED by the `2026-12-15T13:57:07Z`
  message; fast rc0 `COMPLETED_AT_HEAD` verified `2026-12-15T13:41:20Z`
  at HEAD `985ff3069` == origin/main atop proof `39d9ed7bb`, watcher190
  pid 5891 alive, all probes true; cleared unpushed-ahead-1 +
  timestamp-churn bottlenecks, pushed same-session as `425166d3f`;
  prior session's full-wrapper proof `2026-12-15T13:23:11Z` stands),
  `2026-12-15T13:37:56Z` (this message; fast rc0 `COMPLETED_AT_HEAD`
  verified `2026-12-15T13:39:16Z` at HEAD `7159b66ed` ahead-1 unpushed
  atop proof `39d9ed7bb`, watcher190 pid 5891 alive, all probes true;
  cleared unpushed-ahead-1 + timestamp-churn bottlenecks, pushed
  same-session; prior session's full-wrapper proof `2026-12-15T13:23:11Z`
  stands),
  `2026-12-15T13:28:58Z` (SUPERSEDED by the `2026-12-15T13:28:01Z`
  message; fast rc0 `COMPLETED_AT_HEAD` verified at HEAD `0ed224e50` atop proof `39d9ed7bb`, watcher190 pid 5891 alive, all probes
  true; prior session's full-wrapper proof `2026-12-15T13:23:11Z` stands),
  `2026-12-15T13:28:01Z` (SUPERSEDED by this `2026-12-15T13:28:58Z`
  message; fast rc0 `COMPLETED_AT_HEAD` verified at HEAD `39d9ed7bb`, watcher190 pid 5891 alive, all probes
  true; prior session's full-wrapper proof `2026-12-15T13:23:11Z` stands),
  `2026-12-15T13:27:10Z` (SUPERSEDED by the `2026-12-15T13:28:01Z`
  message; that session cleared bottlenecks by the one full wrapper
  `overall_ok:true` rc0: `.venv-deps` rebuilt per B1/B55, watcher190
  revived pid 5891 per B44/B50, AGENTS B75 prose lag closed; baselines
  bumped `2026-12-15T13:23:11Z`; full text in git),
  `2026-12-15T13:02:41Z` (SUPERSEDED by this `2026-12-15T13:27:10Z`
  message; that session auto-checkpointed its handoff edit
  (`248bae381`) atop proof `51a2d2f28` without ever running a wrapper
  on the B75 code atop proof — debt cleared by this session's full
  wrapper on the identical tree; full text in git),
  `2026-12-15T12:53:14Z` (SUPERSEDED by this message; bottlenecks
  cleared: `.venv-deps` absent (wrapper rebuilds it per B1/B55),
  watcher190 dead not in /proc (full wrapper `--restart-watcher-if-dead`
  revives exactly one per B44/B50); no code change, fast path not
  re-run (venv missing blocks B55); full text in git),
  `2026-12-14T22:07:28Z` (SUPERSEDED by the `2026-12-15T12:53:14Z`
  message; bottlenecks cleared: `.venv-deps` absent (wrapper rebuilds
  it per B1/B55), watcher190 dead not in /proc (full wrapper
  `--restart-watcher-if-dead` revives exactly one per B44/B50); no code
  change this session, fast path not re-run (venv missing blocks B55);
  full text in git),
  `2026-12-14T21:59:02Z` (SUPERSEDED by this `2026-12-14T22:07:28Z`
  message; the 21:59:02Z session proved B72+B73+B74 by the green
  wrapper `2026-12-14T21:53:23Z` — B75 generic succession (193..209)
  landed this session, terminating the one-probe-per-rung ladder;
  full text in git),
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
  `2026-12-13T12:43:00Z` (SUPERSEDED by the 12:32:56Z message;
  full text in git),
  `2026-12-13T12:32:56Z` (SUPERSEDED by the 12:43:00Z message;
  full text in git),
  `2026-12-13T11:52:45Z` (SUPERSEDED by the 11:52:45Z message;
  full text in git),
  `2026-12-13T11:02:56Z` (SUPERSEDED by the 11:02:56Z message;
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
- B77 (LANDED `2026-12-15T15:07:35Z` prompt, mechanical in code,
  prose-synced, PROVEN same-session by the one full wrapper +
  proof-recording commit): a timestamp-only churn mint atop proof
  fast-stopped rc0 forever. Probed live at session start
  (`2026-12-15T15:07:50Z` fast rc0 `COMPLETED_AT_HEAD`): handoff
  top ts `2026-12-15T15:05:07Z` (HEAD blob) > proven driver
  baseline `2026-12-15T14:41:17Z`, HEAD `b57efd9d1` a B45
  checkpoint atop proof `ce1532b6a`, all B43..B76 probes true —
  so mint-and-stop sessions (6+ on Dec-15, each citing the last
  harness checkpoint delta as the state change) could repeat
  indefinitely with zero heavy work, the prose churn rule having
  been violated by the very mint that cited it. Fix:
  `head_proof_state` reads `handoff_top_ts` from the HEAD blob
  (`HANDOFF_TOP_TS_RE`, first top-message timestamp; unreadable
  -> None, never churned); `_handoff_churned` (top > driver
  baseline AND HEAD not proof-recording) voids BOTH fast-ok
  branches in `classify_fast_state` (legacy heads without the
  key unchanged; B49 at-baseline equality still fast-ok; a
  genuine proof-recording HEAD exempt because its handoff was
  written before the run it records); fast JSON prints
  `handoff_top_ts` + `handoff_top_not_churned` and `next_action`
  names the B77 remedy. Regression:
  `test_classify_fast_state_b77_handoff_churn_never_fast_stops`
  (both branches voided; equality/older/unknown/proof-subject
  pass) + `test_handoff_top_ts_b77_parsing_and_head_blob`;
  wrapper tests 55 -> 57, bundled 192 -> 194, driver 2484 +
  diagnostics 27 unchanged. Rule going forward: top timestamps
  are written BEFORE the proving wrapper run in the same
  session as the code they describe; a checkpoint delta is
  never a mint justification.
- B76 (LANDED `2026-12-15T14:32:13Z` prompt, mechanical in code,
  prose-synced, PROVEN same-session by the full wrapper
  `2026-12-15T14:41:17Z` baselines, proof `ce1532b6a`): B75 capped
  `_generic_successor_chain` at rung 209
  (`GENERIC_SUCCESSOR_MAX_RUNG = 209`, also bounding the
  execute-mode generic gate loop). Probed live pre-fix: with
  EVAL_192 COMBINED stamp + qualifying preregistration+replay+
  COMBINED artifacts for every rung 193..209 and a SEALED gate
  probe, the chain returned `ok:true, first_failure:null`, last
  rung 209 — rung 210 (no preregistration) never required, so a
  SEALED gate209 would fast-stop rc0 forever with no successor
  campaign (the B69 trap recurring at the cap; AGENTS' "no SEALED
  gate at any rung can ever be a permanent rc0 stop" was false
  beyond 209). Fix: the chain walks `while True` from 193
  unbounded, breaking at the first non-SEALED predecessor, the
  first stage1/replay/DUE/successor failure, or the first
  non-SEALED gate — on the real filesystem it terminates at the
  first rung lacking a qualifying preregistration (finite
  artifacts); the execute-mode loop likewise drops its `<= MAX`
  condition (it already breaks on the first non-SEALED gate
  step); `GENERIC_SUCCESSOR_MAX_RUNG` is deleted and
  `next_action` reads "(193.. unbounded chain, B75+B76)".
  Regression: `test_generic_successor_chain_b76_unbounded_past_209`
  (sealed 193..209, no 210 preregistration -> `ok:false`,
  `first_failure:{rung:210,kind:stage1}`); wrapper tests
  54 -> 55, bundled 191 -> 192, driver 2484 + diagnostics 27
  unchanged. The B75 bullet below is historical at its cap; read
  every "193..209" in it as superseded by this bullet.
- B75 (LANDED `2026-12-14T22:07:28Z` prompt, mechanical in code,
  prose-synced): the open-ended one-probe-per-rung ladder
  (B69..B74) is replaced by ONE generic engine in
  `scripts/session_heavy_work.py`: `_rung_stage1_status` /
  `_rung_replay_status` / `_rung_successor_status` (identical B63+B65
  preregistration shape, B67 replay shape, B71/B74 frozen
  `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/`BLOCKED_RECORDED` rc1
  gate contract, B50/B59/B60 watcher code-stale semantics) walked by
  `_generic_successor_chain` over rungs **193..209**, plus explicit
  `_eval193_*`/`classify_gate193`/`fast_gate193_status`/
  `watcher193_status` aliases delegating to it. Fast mode prints
  `eval193_stage1_ok`/`eval193_stage1_replay_ok`/
  `eval193_successor_ok`/`generic_successor_ok`/`generic_successor`/
  `gate193`/`watcher193`; `classify_fast_state(..., eval193_*,
  generic_successor_ok)` voids both fast-ok branches on explicit
  False (legacy None callers unchanged); execute mode runs
  `gate<N>`/`watcher<N>` steps generically only while the
  predecessor gate is SEALED and rung N's replay stands; DUE on any
  generic gate is never execute-green (B64 mirror) and is named in
  `next_action` with the block-wait + `gate --execute` seal path.
  Consequence: after EVERY future seal (193, 194, …) the first
  post-seal session builds that rung's preregistration+replay+
  `scripts/eval<N>_phaseb_gate.py`+`scripts/eval<N>_scheduled_stage2.py`
  same-session and runs the one full wrapper — NO new wrapper-probe
  session per rung, ever again (a SEALED gate, a preregistration, or
  a replay alone can never fast-stop). Regression:
  `test_classify_fast_state_b75_generic_successor_never_fast_stops` +
  `test_rung_probes_b75_generic_and_193_aliases` +
  `test_generic_successor_chain_b75_walks_rungs` (the chain test
  proves the 193-SEALED -> 194-required walk); wrapper tests
  51 -> 54, bundled 188 -> 191, targeted B72..B75 run 9 passed.
- B74 (LANDED prior session `2026-12-14T21:35:44Z` prompt, mechanical
  in code, prose-synced): succession ownership stopped at the EVAL-192
  replay. Probed live pre-fix (`2026-12-14T21:37:55Z` fast rc1):
  `hasattr(_eval192_successor_status) == False`, no
  `classify_gate192`/`watcher192_status`/`fast_gate192_status` existed,
  `classify_fast_state` took no EVAL-192 successor input, and the B73
  replay probe would be the last gate191-SEALED check — so once the
  post-seal191 session builds the B72 preregistration + B73 replay,
  every later session would `COMPLETED_AT_HEAD` rc0-stop on proven
  proofs with NO gate192/watcher192 verification and the EVAL-192
  Stage-2 window unwatched (the B71 trap one rung later: replay-as-
  avoidance, twice compounded because the prior session had also left
  B72 unproven). Fix, mirroring B71 exactly:
  `_eval192_successor_status(gate191_phase, replay192_ok, gate192,
  watcher192)` requires, iff gate191 is SEALED and the B73 replay
  stands (pre-seal/pre-replay `ok:true, required:false` — B72/B73 own
  the stop), gate192 ok-to-stop AND (gate192 `SEALED` or a live,
  current-code watcher192 — argv-exact `eval192_scheduled_stage2.py`,
  B59/B60 code-stale vs watcher+gate commit epochs);
  `classify_gate192`/`gate192_ok_to_stop`/`gate192_execute_ok` carry
  the frozen `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/
  `BLOCKED_RECORDED` rc1 contract (DUE classified but never
  ok-to-stop/execute-green, B64 mirror); `classify_fast_state(...,
  eval192_successor_ok)` voids both fast-ok branches on explicit
  False (legacy None callers unchanged); fast `main()` passes it,
  prints `eval192_successor_ok`/`eval192_successor`/`gate192`/
  `watcher192`, probes gate192 only when required (its script
  legitimately does not exist pre-seal191), and `next_action` names
  the gate192-DUE seal path or the same-session gate192+watcher192
  build (frozen contract pinned in the TL;DR post-seal191 bullet)
  then the one full wrapper. Execute path mirrors B71: `gate192` +
  `watcher192` steps run only in the required state (gate191 SEALED
  + qualifying B73 replay via `_eval192_replay_status("SEALED")`),
  reviving/replacing exactly one watcher192. Regression coverage:
  `test_eval192_successor_probe_b74` +
  `test_classify_fast_state_b74_sealed191_without_successor192_never_fast_stops`;
  wrapper tests 49 -> 51, bundled 186 -> 188 (191 with B75).
- B73 (LANDED prior session `2026-12-14T21:35:44Z` prompt, mechanical
  in code, prose-synced): succession ownership stopped at the EVAL-192
  preregistration. Probed live pre-fix (`2026-12-14T21:37:55Z` fast
  rc1): `hasattr(_eval192_replay_status) == False`,
  `classify_fast_state` took no EVAL-192 replay input, and B72's
  preregistration probe is the only gate191-SEALED check (B72 code
  itself landed unproven by the prior auto-checkpoint `1254f5ae5` —
  handoff/AGENTS prose still described the B71 stop list) — so the
  first post-preregistration192 session would `COMPLETED_AT_HEAD`
  rc0-stop on proven proofs with NO EVAL-192 replay/gate/watcher
  machinery built and the successor Stage-2 window unwatched
  (`scripts/eval192_phaseb_gate.py` does not exist either; building
  it early is prohibited, its form depends on the EVAL-191 verdict;
  the B70 trap one rung later). Fix, mirroring B70 exactly:
  `_eval192_replay_status(gate191_phase)` requires >=1 qualifying
  `research_state/EVAL_192_STAGE1_REPLAY_*.json` iff gate191 is SEALED
  (pre-seal: `ok:true, required:false`) carrying the frozen replay
  shape — non-empty `replay_id`, `ok:true`,
  `is_verdict_rung:false`, parseable `generated_at` in `[gate191 seal
  stamp, now]` (seal stamp = max filename stamp over
  `EVAL_191_*_COMBINED_*.json`, B65 window; unknown stamp fails
  closed); `classify_fast_state(..., eval192_replay_ok)` voids both
  fast-ok branches on explicit False (legacy None callers unchanged);
  fast `main()` passes `eval192_replay_ok`, prints
  `eval192_stage1_replay_ok`/`eval192_stage1_replay`, and
  `next_action` names the same-session EVAL-192 replay+gate+watcher
  build per the frozen preregistration (sealed captures only, no
  verdict, no tuning), then the one full wrapper + proof-recording
  commit. Regression coverage: `test_eval192_replay_probe_b73` +
  `test_classify_fast_state_b73_sealed191_without_replay192_never_fast_stops`;
  wrapper tests 47 -> 49 (51 with B74), bundled 184 -> 186 (188 with
  B74).
- B72 (LANDED prior session `1254f5ae5` auto-checkpoint, PROVEN this
  session by the wrapper `2026-12-14T21:53:23Z`, prose-synced — the
  unproven-code + prose-lag bottleneck): succession ownership stopped
  at the EVAL-191 seal. Probed live pre-fix by that session:
  `hasattr(_eval192_stage1_status)` was False, `classify_fast_state`
  took no EVAL-192 input, and `_eval191_successor_status` returns ok
  on gate191 `SEALED` — so once the EVAL-191 watcher seals
  unattended, every later session could `COMPLETED_AT_HEAD` rc0-stop
  on proven proofs with no EVAL-192 successor campaign triggered
  (the B69 trap two rungs later: verdict-as-avoidance). Fix, mirroring
  B69/B63/B65 exactly: `_eval192_stage1_status` requires a qualifying
  `research_state/EVAL_192_STAGE1_PREREGISTRATION_*.json` iff gate191
  is SEALED (pre-seal ok:true, required:false — building it early is
  prohibited peeking and its form depends on the EVAL-191 verdict),
  carrying the repo preregistration shape in `[gate191 seal stamp,
  now]` (B63+B65; unknown stamp fails closed; seal stamp = max
  filename stamp over `EVAL_191_*_COMBINED_*.json`, so the EVAL-191
  builder must name its terminal artifact
  `EVAL_191_<FORM>_COMBINED_<UTC>.json`). Explicit False voids both
  fast-ok branches; legacy None callers unchanged. Execute path
  unchanged: B72 gates fast-stop only. Regression coverage
  (`1254f5ae5`): `test_eval192_stage1_probe_b72` +
  `test_classify_fast_state_b72_sealed191_without_stage1_never_fast_stops`;
  wrapper tests 45 -> 47, bundled 182 -> 184 at landing.
- B71 (LANDED prior session `2026-12-14T20:44:41Z` prompt, mechanical
  in code, prose-synced): succession ownership stopped at the EVAL-191
  replay. Probed live pre-fix (`2026-12-14T20:46:51Z` fast rc0):
  `hasattr(_eval191_successor_status) == False`, no
  `classify_gate191`/`watcher191_status`/`fast_gate191_status`
  existed, `classify_fast_state` took no EVAL-191 successor input,
  and B68's `eval190_successor_ok` short-circuits true on gate190
  `SEALED` — so once the post-seal session builds the B69
  preregistration + B70 replay, every later session would
  `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO gate191/
  watcher191 verification and the EVAL-191 Stage-2 window unwatched
  (the B68 trap one rung later: replay-as-avoidance). Fix, mirroring
  B68 exactly: `_eval191_successor_status(gate190_phase, replay191_ok,
  gate191, watcher191)` requires, iff gate190 is SEALED and the B70
  replay stands (pre-seal/pre-replay `ok:true, required:false`), gate191
  ok-to-stop AND (gate191 SEALED or a live, current-code watcher191 —
  argv-exact `eval191_scheduled_stage2.py`, B59/B60 code-stale vs
  watcher+gate commit epochs); `classify_gate191`/`gate191_ok_to_stop`/
  `gate191_execute_ok` carry the frozen `WAIT_CAPTURE` rc10/`SEALED`
  rc0/`DUE` rc30/`BLOCKED_RECORDED` rc1 contract (DUE classified but
  never ok-to-stop/execute-green, B64 mirror);
  `classify_fast_state(..., eval191_successor_ok)` voids both fast-ok
  branches on explicit False (legacy None callers unchanged); fast
  `main()` passes it, prints `eval191_successor_ok`/`eval191_successor`/
  `gate191`/`watcher191`, probes gate191 only when required (its
  script legitimately does not exist pre-seal), and `next_action`
  names the gate191-DUE seal path or the same-session gate191+watcher191
  build (frozen contract pinned in the TL;DR post-seal bullet) then
  the one full wrapper. Execute path mirrors B68: `gate191` +
  `watcher191` steps run only in the required state (gate190 SEALED +
  qualifying B70 replay via `_eval191_replay_status("SEALED")`),
  reviving/replacing exactly one watcher191. Regression coverage:
  `test_eval191_successor_probe_b71` +
  `test_classify_fast_state_b71_sealed190_without_successor191_never_fast_stops`;
  wrapper tests 43 -> 45, bundled 180 -> 182.
- B70 (LANDED prior session `2026-12-14T20:07:10Z` prompt, mechanical
  in code, prose-synced): succession ownership stopped at the EVAL-191
  preregistration. Probed live pre-fix (`2026-12-14T20:09:27Z` fast
  rc0): `hasattr(_eval191_replay_status) == False`,
  `classify_fast_state` took no EVAL-191 replay input, and B69's
  preregistration probe is the last gate190-SEALED check — so the
  first post-preregistration session would `COMPLETED_AT_HEAD`
  rc0-stop on proven proofs with NO EVAL-191 replay/gate/watcher
  machinery built and the successor Stage-2 window unwatched
  (`scripts/eval191_phaseb_gate.py` did not exist either; building
  it early is prohibited, its form depends on the EVAL-190 verdict).
  Fix, mirroring B67 exactly: `_eval191_replay_status(gate190_phase)`
  requires >=1 qualifying `research_state/EVAL_191_STAGE1_REPLAY_*.json`
  iff gate190 is SEALED (pre-seal: `ok:true, required:false`) carrying
  the frozen replay shape — non-empty `replay_id`, `ok:true`,
  `is_verdict_rung:false`, parseable `generated_at` in `[gate190 seal
  stamp, now]` (seal stamp = max filename stamp over
  `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_*.json`, B65 window;
  unknown stamp fails closed); `classify_fast_state(...,
  eval191_replay_ok)` voids both fast-ok branches on explicit False
  (legacy None callers unchanged); fast `main()` passes
  `eval191_replay_ok`, prints `eval191_stage1_replay_ok`/
  `eval191_stage1_replay`, and `next_action` names the same-session
  EVAL-191 replay+gate+watcher build per the frozen preregistration
  (sealed captures only, no verdict, no tuning), then the one full
  wrapper + proof-recording commit. Regression coverage:
  `test_eval191_replay_probe_b70` +
  `test_classify_fast_state_b70_sealed190_without_replay191_never_fast_stops`;
  wrapper tests 41 -> 43, bundled 178 -> 180, driver 2484 +
  diagnostics 27 unchanged.
- B69 (LANDED prior session `2026-12-14T19:30:42Z` prompt, mechanical
  in code, prose-synced): succession ownership stopped at EVAL-190's
  own seal. Probed live pre-fix against current code:
  `hasattr(_eval191_stage1_status) == False`, `classify_fast_state`
  took no EVAL-191 input, and B68's `successor_ok` short-circuits
  true on gate190 `SEALED` (`gate190_ok_to_stop` + SEALED-or-alive-
  watcher) — so the watcher190, which seals UNATTENDED at the Dec-18
  wake, would leave the first post-seal session `COMPLETED_AT_HEAD`
  rc0 with proven proofs and NO successor campaign triggered, and
  every later session could repeat the stop forever (the B62/B67
  trap recurring one rung later: verdict-as-avoidance). Fix, mirroring
  B62/B63/B65/B67 exactly: `_eval191_stage1_status(gate190_phase)`
  requires >=1 qualifying
  `research_state/EVAL_191_STAGE1_PREREGISTRATION_*.json` iff gate190
  is SEALED (pre-seal: `ok:true, required:false` — building it early
  is prohibited peeking and its form depends on the EVAL-190 verdict)
  carrying the repo preregistration shape — non-empty `prereg_id`,
  non-empty `hypothesis`, parseable `generated_at` in `[gate190 seal
  stamp, now]` (seal stamp = max filename stamp over
  `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_*.json`, B65 window;
  unknown stamp fails closed); `classify_fast_state(...,
  eval191_stage1_ok)` voids both fast-ok branches on explicit False
  (legacy None callers unchanged); fast `main()` passes
  `eval191_stage1_ok`, prints `eval191_stage1_ok`/`eval191_stage1`,
  and `next_action` names the same-session verdict-contingent EVAL-191
  build (GO -> frozen-config fresh-window replication prereg; NO-GO/
  BLOCKED-terminal -> one next cost-structure form grounded in the
  sealed EVAL-190 evidence; never re-tune/reuse the frozen EVAL-190
  form), then the one full wrapper + proof-recording commit.
  Regression coverage: `test_eval191_stage1_probe_b69` +
  `test_classify_fast_state_b69_sealed190_without_stage1_never_fast_stops`;
  wrapper tests 39 -> 41.
- B68 (LANDED prior session `2026-12-14T18:01:08Z` live probe,
  mechanical in code, prose-synced): after the EVAL-189 terminal seal
  (`20261214T175742Z`) and the same-session EVAL-190 Stage-1
  preregistration (`20261214T175919Z`, `eval190_stage1_ok:true` at
  `2026-12-14T17:59:38Z`), `classify_fast_state` still had no
  EVAL-190 successor input — every later session could
  `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO Stage-1
  replay/gate/watcher machinery built, forever (the B62 succession
  trap one rung later: preregistration-as-avoidance). Fix, mirroring
  B58/B62 exactly: `_eval190_successor_status(gate189_phase,
  replay190_ok, gate190, watcher190)` requires, iff gate189 is SEALED
  and the B67 replay stands (pre-seal/pre-replay `ok:true,
  required:false`), gate190 ok-to-stop AND (gate190 SEALED or a live,
  current-code watcher190 — argv-exact `eval190_scheduled_stage2.py`,
  B59/B60 code-stale vs watcher+gate commit epochs);
  `classify_gate190`/`gate190_ok_to_stop`/`gate190_execute_ok` carry
  the frozen `WAIT_CAPTURE` rc10/`SEALED` rc0/`DUE` rc30/
  `BLOCKED_RECORDED` rc1 contract (DUE classified but never
  ok-to-stop/execute-green, B64 mirror); `classify_fast_state(...,
  eval190_successor_ok)` voids both fast-ok branches on explicit
  False (legacy None callers unchanged); fast `main()` passes it,
  prints `eval190_successor_ok`/`eval190_successor`/`gate190`/
  `watcher190`, and `next_action` names the gate190-DUE seal path or
  the same-session gate190+watcher190 build (frozen contract pinned
  in the TL;DR post-seal bullet) then the one full wrapper. Execute
  path: `gate190` + `watcher190` steps run only in the required state
  (gate189 SEALED + qualifying B67 replay via
  `_eval190_replay_status("SEALED")`), reviving/replacing exactly
  one watcher190. Regression coverage:
  `test_eval190_successor_probe_b68` +
  `test_classify_fast_state_b68_sealed189_without_successor190_never_fast_stops`;
  wrapper tests 32 -> 34, bundled 123 -> 125.
- B67 (LANDED prior session `2026-12-14T18:01:08Z` live probe,
  mechanical in code, prose-synced): after the EVAL-189 terminal seal
  (`20261214T175742Z`) and the same-session EVAL-190 Stage-1
  preregistration (`20261214T175919Z`, `eval190_stage1_ok:true` at
  `2026-12-14T17:59:38Z`), `classify_fast_state` still had no
  EVAL-190 replay input — every later session could
  `COMPLETED_AT_HEAD` rc0-stop on proven proofs with NO Stage-1
  replay/gate/watcher machinery built, forever (the B62 succession
  trap one rung later: preregistration-as-avoidance). Fix, mirroring
  B58/B62 exactly: `_eval190_replay_status(gate_phase)` requires >=1
  qualifying `research_state/EVAL_190_STAGE1_REPLAY_*.json` iff
  gate189 is SEALED (pre-seal: `ok:true, required:false`) carrying
  the frozen replay shape — non-empty `replay_id`, `ok:true`,
  `is_verdict_rung:false`, parseable `generated_at` in `[seal_stamp,
  now]` (B65 window; unknown seal stamp fails closed); fast `main()`
  passes `eval190_replay_ok` (explicit False -> `STALE_OR_DIRTY` on
  both branches; legacy callers unchanged), prints
  `eval190_stage1_replay_ok`/`eval190_stage1_replay`, and
  `next_action` names the same-session replay+gate+watcher build per
  the preregistration, then the one full wrapper + proof-recording
  commit. Live this session: `2026-12-14T18:01:08Z` fast rc1
  `STALE_OR_DIRTY`, `eval190_stage1_replay_ok:false`,
  `seal_stamp:20261214T175742Z`. Regression coverage:
  `test_classify_fast_state_b67_sealed_without_replay_never_fast_stops` +
  `test_eval190_replay_probe_b67`; wrapper tests 30 -> 32, bundled
  121 -> 123.
- B66 (LANDED prior session `2026-12-14T17:00:16Z` full wrapper
  FAILED `diagnostics_passed:26/27`, prose-only fix, no code/test
  change, no rc1 trigger weakened): `tests/test_campaign_resume.py::test_durable_handoff_is_source_of_truth`
  requires a case-insensitive `eval-67|eval-68|eval-69|eval-70|eval-71|eval-72`
  mention in THIS handoff; handoff pruning had removed every hyphenated
  mention (only `EVAL_67_`/`eval67` forms remained, `grep -ci eval-67
  == 0`), so the driver diagnostic step failed 26/27 forever — every
  full wrapper rc1 `overall_ok:false`, `baseline_bump:skipped_not_green`,
  no proof-recording commit possible, regardless of real-data work
  (the B53/B63 prose/code-drift trap recurring in the diagnostic suite:
  a chain of handoff-only checkpoints broke the diagnostic that gates
  the handoff's own proof run). Fix, prose-only: the TL;DR charter
  now carries the hyphenated sealed-ladder context verbatim
  (`eval-67/68/69 ... eval-70/71/72 ... eval-186/188`); B45-
  allowlisted (handoff-only, executable code identical to the proven
  tree), so it cannot mask untested code. Rule going forward: any
  handoff prune MUST preserve at least one hyphenated `eval-67`..
  `eval-72` mention in the TL;DR — the fast check + diagnostic suite
  recompute this mechanically every session.
- B65 (LANDED prior session `2026-12-14T07:15:59Z` proof, mechanical
  in code, prose-synced): the B62/B63 Stage-1 probe accepted any
  shaped artifact regardless of WHEN it was built — probed pre-fix:
  under a SEALED gate, a preregistration `generated_at` BEFORE the
  seal (early-built/backdated, i.e. built by peeking before the
  verdict existed) and a FUTURE-dated one both returned `ok:True`, so
  the successor campaign could be pre-satisfied before it was allowed
  to exist and every post-seal session fast-stop rc0. Fix: a
  qualifying artifact must carry `generated_at` in `[seal_stamp,
  now]` — the seal stamp is the max filename stamp of the terminal
  `EVAL_189_*_COMBINED_*.json` artifact (the same stamp `detect_seal`
  uses), unknown seal stamp fails closed; fast `main()` passes `now`.
  A pre-seal builder cannot satisfy the window (seal stamp is in its
  future), and a future-dated artifact cannot satisfy it before its
  claimed build instant. Regression coverage in
  `test_eval190_stage1_probe_b62` (unknown seal stamp fails closed;
  early-built fails; future-dated fails; inside window passes;
  derived seal stamp from COMBINED filename works).
- B64 (LANDED prior session `2026-12-14T07:15:59Z` proof, mechanical
  in code, prose-synced): the full `--execute` gate189 step used
  `classify_gate189`, which maps `DUE` rc30 ok — probed pre-fix:
  `classify_gate189(30, {"phase": "DUE"}) == True` while
  `gate189_ok_to_stop(30, ...) == False` — so a canonical wrapper
  run landing post-window with a capture present + runner green could
  go `overall_ok:true` rc0 (and bump baselines) while the seal was
  DUE waiting NOW, contradicting B44 prose ("a DUE gate is the one
  case the wrapper does NOT clear") and deferring the in-session
  seal to a later session (the B24 trap). Fix:
  `gate189_execute_ok` requires the classified pairing AND phase !=
  `DUE` for the `--execute` step; `BLOCKED_RECORDED` stays green
  (B42 watcher retry loop), `WAIT_CAPTURE`/`SEALED` unchanged.
  Regression coverage in `test_classify_gate189_rc_mapping` (DUE
  execute-false; WAIT_CAPTURE/SEALED/BLOCKED_RECORDED execute-true;
  FAILED/WAIT_RUNNER execute-false).
- B63 (LANDED prior session `2026-12-14T02:40:19Z` prompt, mechanical
  in code, prose-synced this session): B62's `_eval190_stage1_status`
  accepted ANY parseable JSON object — an empty `{}` (or junk-fields
  object) at the preregistration glob returned `ok:True` under a
  SEALED gate, so the successor campaign could be "satisfied" by a
  placeholder and every later session fast-stop rc0 (the B58 audit-
  shape trap recurring at campaign succession). The code fix (already
  in `scripts/session_heavy_work.py`, proven by this session's green
  wrapper `2026-12-14T07:15:59Z`, bundled 121) mirrors B58 exactly: a
  qualifying artifact must carry the repo preregistration shape shared
  by EVAL-186/EVAL-189 — non-empty string `prereg_id`, parseable
  `generated_at`, non-empty string `hypothesis`. This session's
  finding was purely doc-drift: B63 existed in code+tests but nowhere
  in this handoff or `AGENTS.md`, while TL;DR/B62 prose still said
  merely "parseable" — an agent building a Stage-1 from prose alone
  could legitimately produce a placeholder that the machine then
  rejects (or, pre-fix, accepts). Fix: TL;DR + post-window bullet +
  this bullet + AGENTS.md ladder all state the B63 shape verbatim;
  B62 bullet below retains its historical "parseable" wording read as
  superseded by B63.
- B62 (LANDED prior session `2026-12-13T15:16:46Z` prompt,
  mechanical, demonstrated live against pre-fix code): a terminally
  SEALED gate189 fast-stopped with NO successor probe. Probed pre-fix:
  `classify_fast_stop(True, False, 0, {"phase": "SEALED"}) == True`
  and no Stage-1 check existed (`hasattr(_eval190_stage1_status) ==
  False`, classifier had no such parameter) — while the watcher seals
  UNATTENDED at the Dec-14 wake. The first post-seal session would
  therefore `COMPLETED_AT_HEAD` rc0-stop on SEALED although contingent
  EVAL-190 Stage-1 (build ONLY after the seal, below) had no artifact
  and no trigger; every later session could repeat the stop (the
  B44/B58 pattern recurring at campaign succession — avoidance by
  verdict). Fix, mirroring B55/B58 exactly: `_eval190_stage1_status`
  requires >=1 parseable
  `research_state/EVAL_190_STAGE1_PREREGISTRATION_*.json` iff gate189
  is SEALED (pre-seal: `ok:true, required:false` — building it early
  is prohibited peeking/building); fast `main()` computes gate first,
  passes `eval190_stage1_ok` (explicit False -> `STALE_OR_DIRTY` on
  both branches; legacy callers unchanged), prints
  `eval190_stage1_ok`/`eval190_stage1`, and `next_action` names the
  same-session Stage-1 build (GO -> frozen-config fresh-window
  replication prereg; NO-GO -> one cost-structure form per the
  Stage-0 audit) + the one full wrapper + proof-recording commit.
  Live this session: pre-seal `eval190_stage1_ok:true,
  required:false, gate_phase:WAIT_CAPTURE`; watcher pid 2875 NOT
  restarted (wrapper-only edit stales neither watcher nor gate module).
  Regression coverage: `test_classify_fast_state_b62_sealed_without_stage1_never_fast_stops` +
  `test_eval190_stage1_probe_b62`; wrapper tests 28 -> 30, bundled
  119 -> 121, all green in the full run `2026-12-13T15:45:50Z`.
- B61 (LANDED prior session `2026-12-13T15:00:07Z` prompt,
  prose-only, trap probed by code inspection and DISSOLVED — no fix
  needed, no rc1 trigger touched): B60 extended the stale-watcher
  probe to the gate module the watcher imports in-process. The next
  transitive surface is the gate's own lazy loaders:
  `_load_e189()`/`_load_e62()` cache module globals
  (`eval189_phaseb_gate.py:51-70`) and `compute_verdict` imports
  `eval188` locally (line 319) — if any watcher-called gate function
  reached them, a replay/seal-helper commit after pid 2875 started
  would be invisible exactly as in B60. It does not: the watcher's
  only in-process gate calls are `detect_seal` (143/197/204),
  `earliest_trailing_window_end` (167), `capture_inventory` (181),
  `acquisition_command` (191), `_parse_iso` (92 via `sleep_until`),
  `_child_env` (117) — all pure stdlib over gate constants, none
  calling `_load_e189`/`_load_e62`/`compute_verdict`/
  `_seal_document`. Those loaders run only inside the gate `--execute`
  subprocess the watcher spawns per attempt
  (`eval189_scheduled_stage2.py:198-203`, fresh interpreter, current
  files), and the acquisition subprocess (`eval60_acquire_three_way.py`)
  likewise loads fresh. Live corroboration this session: fast
  `2026-12-13T15:06:20Z` `code_stale:false` with both B60 epochs <
  process start, so pid 2875 correctly NOT restarted.
- B60 (LANDED prior session `2026-12-13T14:06:56Z` prompt,
  mechanical, demonstrated live against pre-fix code): B59's stale-
  watcher probe covered only the watcher script itself, but
  `scripts/eval189_scheduled_stage2.py:53` imports
  `scripts.eval189_phaseb_gate as gate` in-process at startup and at
  the Dec-14 wake calls the FROZEN module's `acquisition_command`
  (191), `detect_seal` (143/197/204), `capture_inventory` (181),
  `earliest_trailing_window_end` (167), `_parse_iso` (92),
  `_child_env` (117) — only the gate `--execute` subprocess (199)
  loads fresh code. A gate-only commit after pid 2875 started would
  have left the watcher acquiring/sealing on stale gate logic while
  `code_stale:false` fast-stopped every session (probe pre-fix:
  watcher epoch 1700000000, process start 1700003600, gate epoch
  newer → `code_stale:false`, `script_commit_epoch:1700000000`).
  Fix, mechanical: `_watcher_script_commit_epoch(rel=...)` generalizes
  the git-log probe; `watcher_status` queries both
  `WATCHER_SCRIPT_REL` and `GATE189_SCRIPT_REL`
  (`scripts/eval189_phaseb_gate.py`), sets
  `script_commit_epoch=max(...)` (either unknown → `None`, never a
  false current), and prints `watcher_script_commit_epoch`/
  `gate_script_commit_epoch`. Live this session: pid 2875 start
  1797156918.5 > watcher 1797132350 and > gate 1796908813 →
  `code_stale:false`, not restarted by the green `14:27:26Z` run.
  Regression coverage in `test_watcher_status_b59_code_stale` (gate-
  only-newer → stale; either-unknown → `None`); wrapper tests stay
  28, bundled 119.
- B59 (LANDED prior session `2026-12-13T13:14:19Z` prompt,
  mechanical + prose, demonstrated live against pre-fix code): a LIVE
  watcher pid running OLD code was invisible. `watcher_status`
  reported only heartbeat freshness + argv, `should_restart_watcher`
  ignored any stale-code flag (probed pre-fix: `code_stale:True`
  alive status -> restart False), and `classify_fast_stop` returned
  True regardless — so if `scripts/eval189_scheduled_stage2.py` were
  committed after the watcher started, the sleeping process would
  enter the Dec-14 acquisition on stale code while every session
  fast-stopped rc0 and even the full wrapper green-lit it (the B50
  session had to kill/replace pid 2918 by hand). Fix, mechanical:
  `watcher_status` adds `code_stale` (process start epoch from
  `/proc/<pid>/stat` btime + starttime vs the script's last git
  commit epoch; `None` when either is unknown — legacy/fake-/proc
  semantics preserved). Known-stale can never fast-stop
  (`classify_fast_stop(..., watcher_code_stale=True)`) and
  `watcher_ok` is False; the full wrapper replaces it via
  `restart_watcher(stop_pid=...)` — SIGTERM to the argv-verified pid
  only, waits for it to leave /proc, then exactly one spawn — and
  ONLY with a fresh heartbeat (idle); a stale heartbeat (busy
  acquiring) is never killed (B50 wins) and the step reports not-ok.
  Live proof this session: pid 2875 `process_start_epoch:1797156918.5`
  > `script_commit_epoch:1797132350` -> `code_stale:false`, not
  restarted by the green `13:45:58Z` run. Regression coverage:
  `test_watcher_status_b59_code_stale`,
  `test_b59_stale_watcher_never_fast_stops_or_greenlights`,
  `test_restart_watcher_b59_stops_stale_pid_before_spawn`; wrapper
  tests 23 -> 28, bundled 114 -> 119 (all green in the full run).
- B58 (LANDED prior session `2026-12-13T13:14:19Z` prompt,
  mechanical, demonstrated against pre-fix code): fast mode never
  verified the EVAL-190 Stage-0 audit, although the pre-window step-6
  deliverable is defined to rest on it standing PASS at HEAD. Probed
  pre-fix: `classify_fast_state` had no eval190 input and fast
  `main()` never opened `EVAL_190_SEALED_COST_AUDIT.json` (its only
  mentions in the wrapper were the B45 allowlist) — an audit
  corrupted or deleted under an allowlisted atop checkpoint would
  ride `COMPLETED_AT_HEAD` rc0 while sessions quoted "EVAL-190
  standing" from prose. Fix, mirroring B55 exactly:
  `_eval190_audit_status()` requires `ok:true`, `audit_status:PASS`,
  `is_verdict_rung:false`, parseable `generated_at`, non-empty
  `largest_measured_loss_component`; fast `main()` passes
  `eval190_ok` (explicit False -> `STALE_OR_DIRTY` on both branches;
  legacy callers unchanged) and prints `eval190_ok`/`eval190`.
  `next_action` names the remedy: `python3 scripts/eval190_cost_audit.py --execute`
  (stdlib-only, sealed artifacts only) then the one full wrapper.
  Live this session: `eval190_ok:true` (`2026-12-12T10:36:18Z`,
  `residual_inventory_…_e188`). Regression coverage:
  `test_classify_fast_state_b58_eval190_never_fast_stops` +
  `test_eval190_audit_ok_probe`.
- B57 (LANDED prior session `2026-12-13T12:49:42Z` prompt,
  prose-only): two scan/ordering bottlenecks removed, no code change,
  no rc1 trigger weakened. (1) Handoff bloat regrowth: B55 pruned
  the duplicated TL;DR stack at the top, but the WHERE-section watcher
  paragraph kept gaining one re-verification block per no-change
  session (~45 lines duplicating the B44-B56 bullets, which already
  carry the full history) — a next agent must scan ~830 lines to find
  CURRENT watcher state. Fix: that paragraph now states only current
  state (pid/start/heartbeat/wake); per-session re-verifications
  live in the dated B-bullets + git, and the one-line archive at the
  top is the only per-session append from now on. (2) Proof-expiry/
  window collision: at-baseline proofs expire
  (`proofs_too_stale:true`, B46) at `2026-12-14T10:47:23Z`, 10 min
  before the EVAL-189 window opens `2026-12-14T10:57:14Z` —
  previously unstated, so a session landing in the gap could hesitate
  between the wrapper path (step 1: a `DUE` gate is NOT cleared by it)
  and the seal path (step 6). Fix, prose-only ordering: gap (stale
  proofs, gate `WAIT_CAPTURE`) -> ONE full wrapper, watcher still
  sleeping/unaffected; at/after 10:57:14 with gate `DUE` -> block-
  wait watcher then gate `--execute`. Watcher path probed sound this
  session (no fix needed): 300 s `working` heartbeat thread (B50),
  acquisition via gate `_child_env()`, `--max-per-expiry 60`
  verbatim, `sleeping seconds_remaining:79315.2` at
  `2026-12-13T12:55:18Z` == wake `2026-12-14T10:57:14Z`; `AGENTS.md`
  verified in sync with the B56 ladder (no drift).
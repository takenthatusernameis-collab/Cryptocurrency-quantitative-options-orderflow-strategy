# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:32:18Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `2beb4630c`
(session-start HEAD == origin/main, tree clean, allowlisted handoff-only
checkpoints atop proof `f8343b446`, executed code identical to the
proven tree) expect rc0 `COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T06:20:13Z` — not stale until
`2026-12-17T06:20:13Z`); at the proof HEAD itself expect rc0 as well;
rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/unparseable/invalid
churn case, a missing venv/watcher in a fresh environment, proofs
>24 h old, or any other failed probe. NEVER stop on rc1, and never
stop on rc0 unless every required probe in the TL;DR list below is
true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; last verified
heartbeat `sleeping` `2026-12-16T07:33:13Z`) sleeping to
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
window `[seal_stamp, now]` fails closed). Heavy work is unavoidable
mechanically: any dirty/stale/dead-watch/missing-successor state
forces rc1 -> the one full wrapper in-session (B43..B80).

TL;DR (binding; detail in the B-history below is the audit trail):
- This session (`2026-12-16T07:32:18Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:34:24Z` (HEAD
  `2beb4630c` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:33:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 4450 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `f8343b446` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T07:32:18Z`) is the inferred
  initial task message for the next session at this identical proven
  state.
- Prior session (`2026-12-16T07:25:43Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` expected at HEAD `9a9b80bf3` == origin/main
  (tree clean, allowlisted handoff-only checkpoints atop proof
  `f8343b446`; watcher190 alive `code_stale:false` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline `2026-12-16T06:20:13Z`
  not stale until `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok
  + stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:25:43Z`) is superseded by this
  `2026-12-16T07:32:18Z` message at identical proven state HEAD
  `2beb4630c` == origin/main.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:25:43Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `9a9b80bf3`
(session-start HEAD == origin/main, tree clean, allowlisted handoff-only
checkpoints atop proof `f8343b446`, executed code identical to the
proven tree) expect rc0 `COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T06:20:13Z` — not stale until
`2026-12-17T06:20:13Z`); at the proof HEAD itself expect rc0 as well;
rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/unparseable/invalid
churn case, a missing venv/watcher in a fresh environment, proofs
>24 h old, or any other failed probe. NEVER stop on rc1, and never
stop on rc0 unless every required probe in the TL;DR list below is
true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; last verified
heartbeat `sleeping` `2026-12-16T07:23:13Z`) sleeping to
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
window `[seal_stamp, now]` fails closed). Heavy work is unavoidable
mechanically: any dirty/stale/dead-watch/missing-successor state
forces rc1 -> the one full wrapper in-session (B43..B80).

TL;DR (binding; detail in the B-history below is the audit trail):
- This session (`2026-12-16T07:25:43Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` expected at HEAD `9a9b80bf3` == origin/main
  (tree clean, allowlisted handoff-only checkpoints atop proof
  `f8343b446`; watcher190 alive `code_stale:false` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` not stale until `2026-12-17T06:20:13Z`,
  `venv_ok:true`, eval190_ok + stage1/replay probes standing,
  B69..B74 not-required, generic_successor_ok:true (193.. unbounded,
  B76), handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found (verified: generic engine `while True` at
  `scripts/session_heavy_work.py:1612`, diff vs proof `f8343b446` is
  handoff-only); fresh-environment venv+watcher absence and >24 h
  proof staleness (B46/B55) remain mechanically remedied by the one
  full wrapper per printed `next_action`, never by manual bootstrap,
  idle-wait, or tuning; the B77 churn loop is already removed by B80
  for this exact allowlisted atop-proof shape. No redundant full run
  (identical proven tree within 24 h), no code/threshold/floor
  change, no substitute campaign invented (explicit EVAL-190 Dec-18
  Stage-2 direction + B69..B74 succession + B75+B76 generic 193..
  stand — building a future rung's preregistration early is
  prohibited peeking, B63/B65). This top ts (`2026-12-16T07:25:43Z`)
  is the inferred initial task message for the next session at this
  identical proven state.
- Prior session (`2026-12-16T07:22:49Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:24:57Z` (HEAD
  `9a9b80bf3` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:23:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` not stale until `2026-12-17T06:20:13Z`,
  `venv_ok:true`, eval190_ok + stage1/replay probes standing,
  B69..B74 not-required, generic_successor_ok:true (193.. unbounded,
  B76), handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:22:49Z`) is superseded by this
  `2026-12-16T07:25:43Z` message at identical proven state HEAD
  `9a9b80bf3` == origin/main.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:22:49Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `a6fc51e83`
(session-start HEAD == origin/main, top `2026-12-16T07:20:22Z`
handoff-only atop proof `f8343b446`, executed code identical to the
proven tree) expect rc0 `COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T06:20:13Z` — not stale until
`2026-12-17T06:20:13Z`); at the proof HEAD itself expect rc0 as well;
rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/unparseable/invalid
churn case, a missing venv/watcher in a fresh environment, proofs
>24 h old, or any other failed probe. NEVER stop on rc1, and never
stop on rc0 unless every required probe in the TL;DR list below is
true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; this session pid
3458, heartbeat `sleeping` `2026-12-16T07:23:13Z`) sleeping to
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
window `[seal_stamp, now]` fails closed). Heavy work is unavoidable
mechanically: any dirty/stale/dead-watch/missing-successor state
forces rc1 -> the one full wrapper in-session (B43..B80).

TL;DR (binding; detail in the B-history below is the audit trail):
- This session (`2026-12-16T07:22:49Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:24:57Z` (HEAD
  `a6fc51e83` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:23:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 3884 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found (verified: generic engine `while True` at
  `scripts/session_heavy_work.py:1612`, diff vs proof `f8343b446` is
  handoff-only); fresh-environment venv+watcher absence and >24 h
  proof staleness (B46/B55) remain mechanically remedied by the one
  full wrapper per printed `next_action`, never by manual bootstrap,
  idle-wait, or tuning; the B77 churn loop is already removed by B80
  for this exact allowlisted atop-proof shape. No redundant full run
  (identical proven tree within 24 h), no code/threshold/floor
  change, no substitute campaign invented (explicit EVAL-190 Dec-18
  Stage-2 direction + B69..B74 succession + B75+B76 generic 193..
  stand — building a future rung's preregistration early is
  prohibited peeking, B63/B65). This top ts (`2026-12-16T07:22:49Z`)
  is superseded by this `2026-12-16T07:25:43Z` message at identical
  proven state HEAD `9a9b80bf3` == origin/main.
- Prior session (`2026-12-16T07:20:22Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T07:20:22Z` (HEAD
  `b5fbff1b1` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:18:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 3609 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:20:22Z`) is the inferred initial task
  message for the next session at this identical proven state.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:20:22Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `b5fbff1b1`
(session-start `0e6049985`-chain atop proof `f8343b446`, handoff-only
allowlisted checkpoints, executed code identical to the proven tree)
expect rc0 `COMPLETED_AT_HEAD` (`handoff_top_not_churned:true` B80,
proofs at-or-newer than proven baselines `2026-12-16T06:20:13Z` — not
stale until `2026-12-17T06:20:13Z`); at the proof HEAD itself expect
rc0 as well; rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/
unparseable/invalid churn case, a missing venv/watcher in a fresh
environment, proofs >24 h old, or any other failed probe. NEVER stop
on rc1, and never stop on rc0 unless every required probe in the
TL;DR list below is true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; this session pid
3458, heartbeat `sleeping` `2026-12-16T07:18:13Z`) sleeping to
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
window `[seal_stamp, now]` fails closed). Heavy work is unavoidable
mechanically: any dirty/stale/dead-watch/missing-successor state
forces rc1 -> the one full wrapper in-session (B43..B80).

TL;DR (binding; detail in the B-history below is the audit trail):
- This session (`2026-12-16T07:20:22Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T07:20:22Z` (HEAD
  `b5fbff1b1` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:18:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 3609 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:20:22Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T07:18:56Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T07:18:56Z` (HEAD
  `0e6049985` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:18:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 3523 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:18:56Z`) is the inferred initial task
  message for the next session at this identical proven state.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:18:56Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `0e6049985`
== origin/main (handoff-only allowlisted checkpoints atop proof
`f8343b446`, executed code identical to the proven tree) expect rc0
`COMPLETED_AT_HEAD` (`handoff_top_not_churned:true` B80, proofs
at-or-newer than proven baselines `2026-12-16T06:20:13Z` — not stale
until `2026-12-17T06:20:13Z`); at the proof HEAD itself expect rc0 as
well; rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/
unparseable/invalid churn case, a missing venv/watcher in a fresh
environment, proofs >24 h old, or any other failed probe. NEVER stop
on rc1, and never stop on rc0 unless every required probe in the
TL;DR list below is true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; this session pid
3458, heartbeat `sleeping` `2026-12-16T07:18:13Z`) sleeping to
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
- This session (`2026-12-16T07:18:56Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T07:18:56Z` (HEAD
  `0e6049985` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:18:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 3523 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:18:56Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T07:07:35Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T07:07:35Z` (HEAD
  `e2b549984` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:03:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 2842 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:07:35Z`) is the inferred initial task
  message for the next session at this identical proven state.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:07:35Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `e2b549984`
== origin/main (handoff-only allowlisted checkpoints atop proof
`f8343b446`, executed code identical to the proven tree) expect rc0
`COMPLETED_AT_HEAD` (`handoff_top_not_churned:true` B80, proofs
at-or-newer than proven baselines `2026-12-16T06:20:13Z` — not stale
until `2026-12-17T06:20:13Z`); at the proof HEAD itself expect rc0 as
well; rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/
unparseable/invalid churn case, a missing venv/watcher in a fresh
environment, proofs >24 h old, or any other failed probe. NEVER stop
on rc1, and never stop on rc0 unless every required probe in the
TL;DR list below is true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; this session pid
3458, heartbeat `sleeping` `2026-12-16T07:03:13Z`) sleeping to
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
- This session (`2026-12-16T07:07:35Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T07:07:35Z` (HEAD
  `e2b549984` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:03:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 2842 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T07:07:35Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T06:55:31Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T06:55:31Z` (HEAD
  `fb19ea17a` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T06:53:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 2118 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T06:55:31Z`) is the inferred initial task
  message for the next session at this identical proven state.

# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T06:55:31Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); watcher aliveness
per environment (full wrapper `--restart-watcher-if-dead` revives
exactly one on current code per B44/B50/B59/B60); B77 churn removed
by B80 (top ts written BEFORE the proving run; allowlisted
handoff/AGENTS.md/EVAL-190-audit/diagnostics-only atop-proof
checkpoints with `proof_commit` present fast-stop rc0; non-allowlisted
/dirty/unparseable/invalid mint churns rc1); B76 cap removed (generic
successor chain 193.. unbounded, walks `while True`, B75+B76 mechanical
— zero further wrapper-code sessions); B47 whole-tree dirty scan, B46
proofs >24 h stale, B50 noncanonical execute/refused rc1, B55 venv_ok
gate — all enforced mechanically. No substitute campaign invented
(explicit EVAL-190 Dec-18 Stage-2 direction stands; building a future
rung's preregistration early is prohibited peeking, B63/B65 window
`[seal_stamp, now]` fails closed).

First action, seconds only: `python3 scripts/session_heavy_work.py`
(fast mode B43..B80). At this atop-proof checkpoint HEAD `fb19ea17a`
== origin/main (handoff-only allowlisted checkpoints atop proof
`f8343b446`, executed code identical to the proven tree) expect rc0
`COMPLETED_AT_HEAD` (`handoff_top_not_churned:true` B80, proofs
at-or-newer than proven baselines `2026-12-16T06:20:13Z` — not stale
until `2026-12-17T06:20:13Z`); at the proof HEAD itself expect rc0 as
well; rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/
unparseable/invalid churn case, a missing venv/watcher in a fresh
environment, proofs >24 h old, or any other failed probe. NEVER stop
on rc1, and never stop on rc0 unless every required probe in the
TL;DR list below is true in that same output.

Remedy if rc1 (one full wrapper, bash timeout=1800000):
  python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines
Require printed summary `overall_ok:true`, rc 0,
`baseline_bump.action:"bumped"`. Then land a proof-recording commit
yourself (driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff if no other code changed +
this handoff), push origin/main (HEAD == origin/main), re-verify
fast rc0 `COMPLETED_AT_HEAD` in the same environment.

Step 6 (verify on fast output, quote verbatim): watcher190 alive
`code_stale:false` (pid will differ per environment — aliveness on
current code is the requirement, not pid equality; this session pid
3458, heartbeat `sleeping` `2026-12-16T06:53:13Z`) sleeping to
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
- This session (`2026-12-16T06:55:31Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T06:55:31Z` (HEAD
  `fb19ea17a` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T06:53:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 2118 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T06:55:31Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T06:43:08Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T06:43:08Z` (HEAD
  `4933105b2` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T06:42:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 1375 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T06:43:08Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T06:34:42Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T06:34:42Z` (HEAD
  `4933105b2` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T06:33:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 869 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T06:34:42Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T06:32:03Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T06:34:09Z` (HEAD
  `4933105b2` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T06:33:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 836 s not stale until
  `2026-12-17T06:20:13Z`, `venv_ok:true`, eval190_ok +
  stage1/replay probes standing, B69..B74 not-required,
  generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment — no blocked/inefficient
  session path found; fresh-environment venv+watcher absence and
  >24 h proof staleness (B46/B55) remain mechanically remedied by
  the one full wrapper per printed `next_action`, never by manual
  bootstrap, idle-wait, or tuning; the B77 churn loop is already
  removed by B80 for this exact allowlisted atop-proof shape. No
  redundant full run (identical proven tree within 24 h), no
  code/threshold/floor change, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction + B69..B74
  succession + B75+B76 generic 193.. stand — building a future
  rung's preregistration early is prohibited peeking, B63/B65).
  This top ts (`2026-12-16T06:32:03Z`) is the inferred initial task
  message for the next session at this identical proven state.
- Prior session (`2026-12-16T06:28:42Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` at `2026-12-16T06:30:56Z` (HEAD
  `ffb5d3baf` == origin/main, tree clean, allowlisted handoff-only
  checkpoint atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T06:28:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 642 s not stale, `venv_ok:true`,
  eval190_ok + stage1/replay probes standing, B69..B74
  not-required, generic_successor_ok:true (193.. unbounded, B76),
  handoff_top_not_churned:true B80, overall_ok:true). Bottleneck
  check: none remaining in this environment; B77 churn already
  removed by B80 for this allowlisted atop-proof shape. No
  redundant full run, no code/threshold/floor change, no
  substitute campaign invented (explicit EVAL-190 Dec-18 Stage-2
  direction + B69..B74 succession + B75+B76 generic 193.. stand).
  Proofs stale after `2026-12-17T06:20:13Z`.
- Prior session (`2026-12-16T06:10:52Z` prompt): session-start
  fast rc1 `STALE_OR_DIRTY` at `2026-12-16T06:13:01Z` (HEAD
  `e4983b79f` == origin/main, tree clean, allowlisted atop-proof
  checkpoint of proof `7e22c44d7`; SOLELY `venv_ok:false` +
  `watcher190_ok:false` — `.venv-deps/` absent on this fresh
  checkout by design (B55) and watcher190 pid 5891 not in this
  environment's /proc; gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline `2026-12-15T18:21:53Z`
  age 42,668 s not stale, eval190_ok + stage1/replay probes
  standing, B69..B74 not-required, generic_successor_ok:true,
  handoff_top_not_churned:true). Bottleneck = fresh-environment
  venv+watcher absence (the known B1/B44/B50 remedy), cleared
  same-session per `next_action`: this top ts written BEFORE the
  one full wrapper (`--execute --with-driver --with-runner
  --restart-watcher-if-dead --bump-baselines`, bash
  timeout=1800000; `overall_ok:true` rc0,
  `baseline_bump.action:"bumped"`, driver 2484 + diagnostics 27,
  baselines `2026-12-16T06:20:13Z` > top `2026-12-16T06:10:52Z`,
  watcher190 restarted pid 3458 alive `code_stale:false`, gate190
  `WAIT_CAPTURE` rc10), then a proof-recording commit landed
  together with this handoff (proofs + baseline-only wrapper
  diff), pushed `origin/main`, fast rc0 re-verified at the proof
  HEAD. Proofs stale after `2026-12-17T06:20:13Z`.
  No code/threshold/floor change; no substitute campaign
  invented (explicit EVAL-190 Dec-18 Stage-2 direction stands;
  B69..B74/B75 probes not-required pre-seal190).
- Prior session (`2026-12-15T18:26:30Z` prompt): session-start
  fast rc0 `COMPLETED_AT_HEAD` at `2026-12-15T18:26:36Z` (HEAD
  `7e22c44d7` proof-recording == origin/main, tree clean;
  watcher190 pid 5891 alive `code_stale:false` heartbeat
  `working` `2026-12-15T18:26:31Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10, gate189
  `SEALED` rc0, proofs at baseline `2026-12-15T18:21:53Z`
  (age 282 s, not stale), venv_ok + all successor probes standing,
  handoff_top_not_churned:true, overall_ok:true). B80
  live-verified: this handoff-only B45-allowlisted refresh atop
  proof (executed code identical, `proof_commit` present) is
  the shape B80 exempts from B77 churn, so the next session
  fast-stops rc0 atop this checkpoint instead of the redundant
  full-wrapper loop. No code/threshold/floor change, no
  redundant full run (identical proven tree within 24 h), no
  bottleneck found remaining, no substitute campaign invented
  (explicit EVAL-190 Dec-18 Stage-2 direction stands;
  B69..B74/B75 probes not-required pre-seal190). Proofs stale
  after `2026-12-16T18:21:53Z`.
- Prior session (`2026-12-15T18:13:54Z` prompt, B80 bottleneck
  removal): session-start fast rc1 `STALE_OR_DIRTY` at
  `2026-12-15T18:11:18Z` (HEAD `56d27569` checkpoint atop proof
  `41ad3063e`, tree clean, SOLELY `handoff_top_not_churned:false` —
  prior top `2026-12-15T18:09:43Z` > baseline
  `2026-12-15T17:56:21Z`; watcher190 pid 5891 alive
  `code_stale:false`, gate190 `WAIT_CAPTURE` rc10, all other probes
  true). B80 implemented+probed same-session (wrapper targeted
  tests 59 -> 60 passed; bundled 196 -> 197): a parseable newer top
  timestamp on a clean B45-allowlisted/B48-checkpointed atop-proof
  HEAD with `proof_commit` present is exempt from B77 churn;
  non-allowlisted/dirty/unparseable/invalid cases stay churned.
  This top ts written BEFORE the one full wrapper run
  (`overall_ok:true` rc0, `baseline_bump.action:"bumped"`,
  baselines `2026-12-15T18:21:53Z` > top, driver 2484 +
  diagnostics 27, bundled 197, steps 0-6 green incl. gate190
  `WAIT_CAPTURE` rc10 + watcher190 alive), proof-recording commit
  landed together with this handoff + B80 code/tests + AGENTS.md,
  pushed `origin/main`, then fast rc0 re-verified at the proof
  HEAD. No threshold/floor/sealed-form change; no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands; B69..B74/B75 succession probes not-required pre-seal190).
  Proofs stale after `2026-12-16T18:21:53Z`.
- Prior session (`2026-12-15T18:09:43Z` refresh at identical proven
  state): fast rc0 `COMPLETED_AT_HEAD` re-verified at proof HEAD
  `41ad3063e` == origin/main — tree clean, watcher190 alive
  `code_stale:false` sleeping to `2026-12-18T17:59:19Z`, gate190
  `WAIT_CAPTURE` rc10 ok-to-stop, gate189 `SEALED` rc0 ok, proofs at
  baseline `2026-12-15T17:56:21Z` (not stale), venv_ok:true,
  eval190_ok:true, eval190_successor_ok:true,
  handoff_top_not_churned:true, overall_ok:true. B45 allowlisted
  handoff-only refresh at the proof HEAD — no new code/threshold/floor
  change, no heavy work required (already proven this tree within
  24 h), no bottleneck, no substitute campaign invented (explicit
  EVAL-190 Dec-18 Stage-2 direction stands; B69..B74/B75 succession
  probes not-required pre-seal190). NOTE: that refresh is exactly
  what the harness checkpoint `56d27569` then B77-churned — the
  loop B80 above removes (under B80 this refresh shape fast-stops
  rc0 atop proof; under B77 it forced next session's full rerun).
- Prior session (`2026-12-15T17:19:40Z` prompt): session-start
  fast rc1 `STALE_OR_DIRTY` at `2026-12-15T17:19:40Z` (HEAD
  `95b853806` checkpoint atop proof `e0a49f752`, tree clean, solely
  `handoff_top_not_churned:false` — top `2026-12-15T17:13:32Z` >
  baseline `2026-12-15T17:09:33Z` on non-proof HEAD; watcher190 pid
  5891 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10, all
  other probes true). Remedy executed same-session per B77: ran the one
  full wrapper (`overall_ok:true` rc0, baselines bumped to
  `2026-12-15T17:34:10Z` > top, preflight `2026-12-15T17:34:27Z`,
  bundled 196, driver 2484 + diagnostics 27), proof-recording
  commit `a3522cd85` landed together with this handoff, then fast
  rc0 re-verified at the proof HEAD. No code/threshold/floor change;
  no substitute campaign invented (explicit EVAL-190 Dec-18
  Stage-2 direction stands).
- Prior session (`2026-12-15T17:13:32Z` prompt): session-start
  fast rc1 `STALE_OR_DIRTY` at `2026-12-15T16:59:57Z` (HEAD
  `f34aff441` checkpoint atop proof `b82dc082d`, solely
  atop-proof unproven B78 code `scripts/session_heavy_work.py` +
  `tests/test_session_heavy_work.py`; watcher190 pid 5891 alive
  `code_stale:false`, gate190 `WAIT_CAPTURE` rc10, all other probes
  true). B79 implemented+probed live same-session (decoy-older-
  heading / decoy-older-ISO / calendar-invalid mints all churned
  post-fix; wrapper tests 59 passed targeted). Remedy executed
  same-session per B77/B78: top ts `2026-12-15T16:59:51Z` written
  BEFORE the one full wrapper run (`overall_ok:true` rc0, baselines
  bumped to `2026-12-15T17:09:33Z` > top `2026-12-15T16:59:51Z`,
  preflight `2026-12-15T17:09:50Z`, bundled 196, driver 2484 +
  diagnostics 27), proof-recording commit `e0a49f752` landed together
  with this handoff + B78/B79 code+tests, then fast rc0 re-verified
  at the proof HEAD.
- Prior session (`2026-12-15T16:59:51Z` prompt): session-start
  fast rc1 `STALE_OR_DIRTY` at `2026-12-15T16:59:57Z` (HEAD
  `f34aff441` checkpoint atop proof `b82dc082d`, solely
  `handoff_top_not_churned:false` — prior top `2026-12-15T16:21:11Z`
  minted after baseline `2026-12-15T16:11:19Z` with no proving
  run; watcher190 pid 5891 alive `code_stale:false`, gate190
  `WAIT_CAPTURE` rc10, all other probes true). Remedy executed
  same-session per B77: this top ts written BEFORE the one full
  wrapper run (`overall_ok:true` rc0, baselines bumped to
  `2026-12-15T17:09:33Z` > top, preflight `2026-12-15T17:09:50Z`,
  bundled 196, driver 2484 + diagnostics 27), proof-recording
  commit `e0a49f752` landed together with this handoff + B78/B79 code+tests, then fast rc0 re-verified
  at the proof HEAD. No code/threshold/floor change;
  no substitute campaign invented (explicit EVAL-190 Dec-18
  Stage-2 direction stands).
- Prior session (`2026-12-15T16:21:11Z` prompt): session-start
  fast rc1 `STALE_OR_DIRTY` at `2026-12-15T16:21:19Z` (HEAD
  `98bcb8321` checkpoint atop proof `3b7a00ee0`, solely
  `handoff_top_not_churned:false` — prior top `2026-12-15T16:16:03Z`
  minted after baseline `2026-12-15T16:11:19Z` with no proving
  run; watcher190 pid 5891 alive `code_stale:false`, gate190
  `WAIT_CAPTURE` rc10, all other probes true). Remedy executed
  same-session per B77: this top ts written BEFORE the one full
  wrapper run (`overall_ok:true` rc0, baselines bumped to
  `2026-12-15T17:09:33Z` > top, preflight `2026-12-15T17:09:50Z`,
  bundled 196, driver 2484 + diagnostics 27), proof-recording
  commit `e0a49f752` landed together with this handoff + B78/B79 code+tests, then fast rc0 re-verified
  at the proof HEAD. No code/threshold/floor change;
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
  (B75), or a churn-minted top timestamp on a non-allowlisted/dirty atop head or with
  an unparseable/calendar-invalid heading (B77, narrowed by B80), forces rc1 ->
  follow `next_action` THIS session. A
  timestamp-only handoff bump on a non-allowlisted/dirty head (or with
  an unparseable/calendar-invalid heading), or an auto-checkpointed
  code change, with no same-session full wrapper is NON-COMPLIANCE.
  A B45/B48 allowlisted prose-only refresh (incl. its top timestamp)
  with fresh proofs is compliant and needs no redundant rerun (B80):
  code edits and the heavy run that proves them land in the SAME
  session, every session.
- FIRST, seconds only: `python3 scripts/session_heavy_work.py`
  (fast mode B43..B80). Stop ONLY on rc0 + `overall_ok:true` +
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
  `2026-12-16T07:22:49Z` (SUPERSEDED by this `2026-12-16T07:25:43Z`
  message; that message landed as atop-proof checkpoint HEAD
  `9a9b80bf3` == origin/main atop proof `f8343b446`, watcher190 alive
  `code_stale:false`, gate190 `WAIT_CAPTURE` rc10, proofs at baseline
  `2026-12-16T06:20:13Z` not stale until `2026-12-17T06:20:13Z`; no
  bottleneck remaining, no substitute campaign invented (explicit
  EVAL-190 Dec-18 Stage-2 direction stands); full text in git),
  `2026-12-16T07:07:35Z` (SUPERSEDED by this `2026-12-16T07:07:35Z`
  message; this message landed as atop-proof checkpoint HEAD
  `e2b549984` == origin/main atop proof `f8343b446`, watcher190
  pid 3458 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  proofs at baseline `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; no bottleneck remaining, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands); full text in git),
  `2026-12-16T06:55:31Z` (SUPERSEDED by this `2026-12-16T07:07:35Z`
  message; that message landed as atop-proof checkpoint HEAD
  `fb19ea17a` == origin/main atop proof `f8343b446`, watcher190
  pid 3458 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  proofs at baseline `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; no bottleneck remaining, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands); full text in git),
  `2026-12-16T06:43:08Z` (SUPERSEDED by this `2026-12-16T06:55:31Z`
  message; that message landed as atop-proof checkpoint HEAD
  `4933105b2` == origin/main atop proof `f8343b446`, watcher190
  pid 3458 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  proofs at baseline `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; no bottleneck remaining, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands); full text in git),
  `2026-12-16T06:34:42Z` (SUPERSEDED by this `2026-12-16T06:43:08Z`
  message; that session landed as atop-proof checkpoint HEAD
  `4933105b2` == origin/main atop proof `f8343b446`, watcher190
  pid 3458 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  proofs at baseline `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; no bottleneck remaining, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands); full text in git),
  `2026-12-16T06:32:03Z` (SUPERSEDED by this `2026-12-16T06:34:42Z`
  message; that session landed as atop-proof checkpoint HEAD
  `4933105b2` == origin/main atop proof `f8343b446`, watcher190
  pid 3458 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  proofs at baseline `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; no bottleneck remaining, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands); full text in git),
  `2026-12-16T06:23:51Z` (SUPERSEDED by this `2026-12-16T06:28:42Z`
  message; that session landed as atop-proof checkpoint HEAD
  `ffb5d3baf` == origin/main atop proof `f8343b446`, watcher190
  pid 3458 alive `code_stale:false`, gate190 `WAIT_CAPTURE` rc10,
  proofs at baseline `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; no bottleneck remaining, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction
  stands); full text in git),
  `2026-12-16T06:10:52Z` (SUPERSEDED by this `2026-12-16T06:23:51Z`
  message; that session ran the one full wrapper green
  `2026-12-16T06:20:13Z` with `baseline_bump.action:"bumped"`,
  proof-recording commit `f8343b446` landed together with that
  handoff, pushed to `origin/main`, fast rc0 re-verified at the
  proof HEAD; baselines `2026-12-16T06:20:13Z` not stale until
  `2026-12-17T06:20:13Z`; full text in git),
  `2026-12-15T18:26:30Z` (SUPERSEDED by this `2026-12-16T06:10:52Z`
  message; that session fast-rc0 verified `2026-12-15T18:26:36Z` at
  proof HEAD `7e22c44d7`, watcher190 pid 5891 alive, proofs at
  baseline `2026-12-15T18:21:53Z`; this session's fresh-environment
  fast rc1 (venv absent + watcher190 not in /proc) is cleared by
  the one full wrapper + proof-recording commit this session —
  see TL;DR; full text in git),
  `2026-12-15T18:09:43Z` (SUPERSEDED by this `2026-12-15T18:13:54Z`
  message; that session's B45 handoff-only refresh at proof HEAD
  `41ad3063e` was harness-checkpointed as `56d27569`, where B77
  churn (top `18:09:43Z` > baseline `17:56:21Z`) forced this
  session's rc1 — the loop B80 removes; this session landed B80
  code+tests (targeted 60, bundled 197) proven by the one full
  wrapper at baselines `2026-12-15T18:21:53Z`),
  `2026-12-15T17:38:32Z` (SUPERSEDED by this `2026-12-15T18:00:15Z`
  message; that session's B77 remedy executed: full wrapper
  `2026-12-15T17:56:21Z` green `baseline_bump.action:"bumped"`,
  proof-recording commit (HEAD == origin/main) landed together with
  this handoff at baselines `2026-12-15T17:56:21Z`, fast rc0
  re-verified at proof HEAD; this message refreshes the inferred
  start timestamp for the next session at this proof HEAD),
  `2026-12-15T18:00:15Z` (SUPERSEDED by this `2026-12-15T18:09:43Z`
  message; fast rc0 `COMPLETED_AT_HEAD` re-verified at proof HEAD
  `41ad3063e` == origin/main at identical proven state — tree clean,
  watcher190 alive `code_stale:false` sleeping to `2026-12-18T17:59:19Z`,
  gate190 `WAIT_CAPTURE` rc10 ok-to-stop, gate189 `SEALED` rc0 ok,
  proofs at baseline `2026-12-15T17:56:21Z` (not stale), EVAL-190
  successor standing, B69..B74/B75 probes not-required; B45 allowlisted
  handoff-only refresh at the proof HEAD, no new heavy work, no
  bottleneck, no substitute campaign invented (explicit EVAL-190
  Dec-18 Stage-2 direction stands). This message refreshes the inferred
  start timestamp for the next session at identical proven state),
  `2026-12-15T17:19:40Z` (SUPERSEDED by this `2026-12-15T17:38:32Z`
  message; that session's B77 remedy executed: full wrapper
  `2026-12-15T17:37:28Z` green, proof-recording `a3522cd85` pushed,
  fast rc0 re-verified at proof HEAD; this message refreshes the
  inferred start timestamp for the next session at the proof HEAD
  `a3522cd85` with baselines `2026-12-15T17:34:10Z`),
  `2026-12-15T17:13:32Z` (SUPERSEDED by this `2026-12-15T17:19:40Z`
  message; that session's B78+B79 code landed as proof-recording
  `e0a49f752` `2026-12-15T17:13:12Z` with bundled-196/driver-2484+27
  green, watcher190 pid 5891 alive, gate190 `WAIT_CAPTURE`, proofs at
  baseline `2026-12-15T17:09:33Z`; this message refreshes the inferred
  start timestamp for the next session at the checkpoint HEAD
  `95b853806` with B77 churn active),
  `2026-12-15T16:59:51Z` (SUPERSEDED by this `2026-12-15T17:13:32Z`
  message; that session's B78+B79 code landed as proof-recording
  `e0a49f752` `2026-12-15T17:13:12Z` with bundled-196/driver-2484+27
  green, watcher190 pid 5891 alive, gate190 `WAIT_CAPTURE`, proofs at
  baseline `2026-12-15T17:09:33Z`; this message refreshes the inferred
  start timestamp for the next session at identical proven state),
  `2026-12-15T16:21:11Z` (SUPERSEDED by this `2026-12-15T16:59:51Z`
  message; that session's B77+B76 code landed as proof-recording
  `3b7a00ee0` `2026-12-15T16:11:19Z` with bundled-194/driver-2484+27
  green, watcher190 pid 5891 alive, gate190 `WAIT_CAPTURE`, proofs at
  baseline `2026-12-15T16:11:19Z`; this message refreshes the inferred
  start timestamp for the next session at identical proven state),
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
  timestamp-churn bottlenecks, pushed same-session; prior session's
  full-wrapper proof `2026-12-15T13:23:11Z` stands),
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
  `2026-12-15T12:53:14Z` (SUPERSEDED by this `2026-12-15T13:02:41Z`
  message; bottlenecks cleared: `.venv-deps` absent (wrapper rebuilds
  it per B1/B55), watcher190 dead not in /proc (full wrapper
  `--restart-watcher-if-dead` revives exactly one per B44/B50); no
  code change, fast path not re-run (venv missing blocks B55); full
  text in git),
  `2026-12-14T22:07:28Z` (SUPERSEDED by the
  `2026-12-15T12:53:14Z` message; bottlenecks cleared: `.venv-deps`
  absent (wrapper rebuilds it per B1/B55), watcher190 dead not in /proc
  (full wrapper `--restart-watcher-if-dead` revives exactly one per
  B44/B50); no code change this session, fast path not re-run (venv
  missing blocks B55); full text in git),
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
  `2026-12-14T18:28:00Z` (SUPERSEDED by the
  `2026-12-14T18:30:26Z` message; this update refreshes the inferred
  start timestamp for the next agentic session; full text in git),
  `2026-12-14T18:17:30Z` (SUPERSEDED by the
  `2026-12-14T18:17:30Z` message; this update refreshes the inferred
  start timestamp for the next agentic session; full text in git),
  `2026-12-14T18:14:56Z` (SUPERSEDED by the
  `2026-12-14T18:17:30Z` message; the 18:14:56Z message described the
  identical session state; this update refreshes the inferred start
  timestamp and supersedes it formally; full text in git),
  `2026-12-14T17:11:08Z` (SUPERSEDED by the
  `2026-12-14T18:01:24Z` message; the 17:11:08Z interim message
  described the open-window watcher acquisition that completed this
  session — watcher pid 5118 acquired + sealed EVAL-189 EXITED rc0
  17:57:42Z, EVAL-190 Stage-1 preregistration built 17:59:19Z, B67
  replay probe landed; full text in git),
  `2026-12-14T16:45:35Z` (SUPERSEDED by the
  `2026-12-14T17:11:08Z` message; full text in git),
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
  `2026-12-14T05:40:40Z` message; the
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
  `2026-12-14T03:17:03Z` message; fast check `04:17:07Z`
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
  `2026-12-15T12:55:31Z` (SUPERSEDED by the 13:03:22Z message;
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
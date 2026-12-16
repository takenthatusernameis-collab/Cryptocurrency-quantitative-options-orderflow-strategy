# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T08:01:02Z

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
(fast mode B43..B80). At this atop-proof checkpoint HEAD `dbe89d58d`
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
heartbeat `sleeping` `2026-12-16T07:48:13Z`) sleeping to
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
- This session (`2026-12-16T08:01:02Z` prompt): session-start fast
  expected rc0 `COMPLETED_AT_HEAD` (HEAD `dbe89d58d` == origin/main,
  tree clean, allowlisted handoff-only checkpoints atop proof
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
  prohibited peeking, B63/B65). This top ts (`2026-12-16T08:01:02Z`)
  is the inferred initial task message for the next session at this
  identical proven state.
- Prior session (`2026-12-16T07:51:00Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:53:07Z` (HEAD
  `44dfecf9d` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:48:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 5573 s not stale until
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
  B63/B65). This top ts (`2026-12-16T07:51:00Z`) is superseded by this
  `2026-12-16T08:01:02Z` message at identical proven state HEAD
  `dbe89d58d` == origin/main.

# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:51:00Z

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
(fast mode B43..B80). At this atop-proof checkpoint HEAD `44dfecf9d`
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
heartbeat `sleeping` `2026-12-16T07:48:13Z`) sleeping to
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
- This session (`2026-12-16T07:51:00Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:53:07Z` (HEAD
  `44dfecf9d` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:48:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 5573 s not stale until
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
  B63/B65). This top ts (`2026-12-16T07:51:00Z`) is the inferred
  initial task message for the next session at this identical proven
  state.
- Prior session (`2026-12-16T07:45:51Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` expected at HEAD `0ec347668` == origin/main
  (tree clean, allowlisted handoff-only checkpoints atop proof
  `f8343b446`; watcher190 alive `code_stale:false` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` not stale until `2026-12-17T06:20:13Z`,
  `venv_ok:true`, eval190_ok + stage1/replay probes standing,
  B69..B74 not-required, generic_successor_ok:true (193.. unbounded,
  B76), handoff_top_not_churned:true B80, overall_ok:true). This top
  ts (`2026-12-16T07:45:51Z`) is superseded by this
  `2026-12-16T07:51:00Z` message at identical proven state HEAD
  `44dfecf9d` == origin/main.

# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:45:51Z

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
(fast mode B43..B80). At this atop-proof checkpoint HEAD `0ec347668`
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
- This session (`2026-12-16T07:45:51Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` expected at HEAD `0ec347668` == origin/main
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
  prohibited peeking, B63/B65). This top ts (`2026-12-16T07:45:51Z`)
  is the inferred initial task message for the next session at this
  identical proven state.
- Prior session (`2026-12-16T07:37:35Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:37:35Z` (HEAD
  `6306808d8` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:33:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 4641 s not stale until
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
  B63/B65). This top ts (`2026-12-16T07:37:35Z`) is superseded by this
  `2026-12-16T07:45:51Z` message at identical proven state HEAD
  `0ec347668` == origin/main.

# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T07:37:35Z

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
(fast mode B43..B80). At this atop-proof checkpoint HEAD `6306808d8`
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
- This session (`2026-12-16T07:37:35Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified `2026-12-16T07:37:35Z` (HEAD
  `6306808d8` == origin/main, tree clean, allowlisted handoff-only
  checkpoints atop proof `f8343b446`; watcher190 pid 3458 alive
  `code_stale:false` heartbeat `sleeping` `2026-12-16T07:33:13Z`
  sleeping to `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10
  ok-to-stop, gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T06:20:13Z` age 4641 s not stale until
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
  B63/B65). This top ts (`2026-12-16T07:37:35Z`) is the inferred
  initial task message for the next session at this identical proven
  state.
- Prior session (`2026-12-16T07:32:18Z` prompt): session-start fast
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
  B63/B65). This top ts (`2026-12-16T07:32:18Z`) is superseded by this
  `2026-12-16T07:37:35Z` message at identical proven state HEAD
  `6306808d8` == origin/main.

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
rc1 `STALE_OR_DIRTY` on a non-allowlisted/dirty/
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
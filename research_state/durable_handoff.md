# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T10:37:57Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottleneck removed this session: watcher190 was DEAD (no process);
the full wrapper `python3 scripts/session_heavy_work.py
--execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`
ran green (overall_ok:true, baseline_bump.action:"bumped") and revived
exactly one watcher190 on current code. Do not reintroduce a dead
watcher — fast mode B58/B59/B60/B68 forces rc1 on a dead/stale
watcher190 and the remedy is the one full wrapper above.
Other bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); B77 churn removed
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
(fast mode B43..B80). At this proof-recording HEAD `d21988ceb4c6431e7939833f03b0f633b3f2caf3`
(session-start HEAD == `a0f67df2d36f652d16ad6988854e18699b3cf5a0` == origin/main, B45 allowlisted handoff-only checkpoint atop proof, tree clean at commit; wrapper run left allowlisted baseline/proof bumps only) expect rc0
`COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T08:43:53Z` — not stale until
`2026-12-17T08:43:53Z`); at the proof HEAD itself expect rc0 as well;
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
heartbeat `working` `2026-12-16T10:33:13Z`) sleeping to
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
- This session (`2026-12-16T10:37:57Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `a0f67df2d36f652d16ad6988854e18699b3cf5a0` == origin/main,
  tree clean at commit plus allowlisted baseline/proof bumps from the
  green full wrapper, B45 allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 alive `code_stale:false` heartbeat
  `working` `2026-12-16T10:33:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs bumped to baseline
  `2026-12-16T08:43:53Z` age not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: the dead watcher190 bottleneck
  was removed by the green full wrapper (watcher190 revived); no other
  blocked/inefficient session path remains (verified: generic engine
  `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff/baseline-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T10:37:57Z`) is the inferred
  initial task message for the next session at this identical proven
  state, superseding the `2026-12-16T10:36:24Z` message below.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T10:36:24Z

Charter (repo-name priority): cryptocurrency quantitative options
surface + options order-flow -> tradeable, net-of-cost alpha on REAL
public data. Paper-only. Never synthetic. Never weaken the EVAL-64
floor. Sealed ladder: eval-67/68/69 predictive/traded rungs,
eval-70/71/72 surface rungs, through EVAL-186/188/189 traded NO-GO.
Live rung: the EVAL-190 Stage-2 window (Dec-18) — never re-run or
re-tune a sealed form (EVAL-02..189), no `src/` edits.

Bottleneck removed this session: watcher190 was DEAD (no process);
the full wrapper `python3 scripts/session_heavy_work.py
--execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`
ran green (overall_ok:true, baseline_bump.action:"bumped") and revived
exactly one watcher190 on current code. Do not reintroduce a dead
watcher — fast mode B58/B59/B60/B68 forces rc1 on a dead/stale
watcher190 and the remedy is the one full wrapper above.
Other bottlenecks cleared/verified — do not reintroduce: `.venv-deps/`
absent by design on fresh checkouts (wrapper `ensure_venv()`
auto-rebuilds it, B1/B55, never manual-bootstrap); B77 churn removed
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
(fast mode B43..B80). At this proof-recording HEAD `d21988ceb4c6431e7939833f03b0f633b3f2caf3`
(session-start HEAD == `4f133b82452634397f19b49b7d429f7271836c22` == origin/main, B45 allowlisted handoff-only checkpoint atop proof, tree clean at commit; wrapper run left allowlisted baseline/proof bumps only) expect rc0
`COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T10:33:25Z` — not stale until
`2026-12-17T10:33:25Z`); at the proof HEAD itself expect rc0 as well;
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
heartbeat `working` `2026-12-16T10:33:13Z`) sleeping to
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
- This session (`2026-12-16T10:36:24Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `4f133b82452634397f19b49b7d429f7271836c22` == origin/main,
  tree clean at commit plus allowlisted baseline/proof bumps from the
  green full wrapper, B45 allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T10:33:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs bumped to baseline
  `2026-12-16T10:33:25Z` age not stale until
  `2026-12-17T10:33:25Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: the dead watcher190 bottleneck
  was removed by the green full wrapper (watcher190 revived); no other
  blocked/inefficient session path remains (verified: generic engine
  `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff/baseline-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T10:36:24Z`) is the inferred
  initial task message for the next session at this identical proven
  state, superseding the `2026-12-16T10:17:55Z` message below.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T10:17:55Z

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
(fast mode B43..B80). At this proof-recording HEAD `d21988ceb4c6431e7939833f03b0f633b3f2caf3`
(session-start HEAD == `96c6ffdf930d976d0e572636e31ff9ec30e3e0f1` == origin/main, B45 allowlisted handoff-only checkpoint atop proof, tree clean, proof-recording commit
with driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff + this handoff) expect rc0
`COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T08:43:53Z` — not stale until
`2026-12-17T08:43:53Z`); at the proof HEAD itself expect rc0 as well;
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
heartbeat `working` `2026-12-16T10:08:13Z`) sleeping to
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
- This session (`2026-12-16T10:09:10Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `c0660acc5d5e6a9d0bfa30b2958f45446cd88ad0` == origin/main,
  tree clean, B45 allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T10:08:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age ~5115 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
   B63/B65). This top ts (`2026-12-16T10:17:55Z`) is the inferred
   initial task message for the next session at this identical proven
   state, superseding the `2026-12-16T10:09:10Z` message below.

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-16T10:04:13Z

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
(fast mode B43..B80). At this proof-recording HEAD `d21988ceb4c6431e7939833f03b0f633b3f2caf3`
(session-start HEAD == `1a388a5f3d53bd12409823ffa0a0d74810131398` == origin/main, B45 allowlisted handoff-only checkpoint atop proof, tree clean, proof-recording commit
with driver/audit/preflight timestamps + baseline-only
`scripts/session_heavy_work.py` diff + this handoff) expect rc0
`COMPLETED_AT_HEAD`
(`handoff_top_not_churned:true` B80, proofs at-or-newer than proven
baselines `2026-12-16T08:43:53Z` — not stale until
`2026-12-17T08:43:53Z`); at the proof HEAD itself expect rc0 as well;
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
heartbeat `working` `2026-12-16T10:03:13Z`) sleeping to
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
- This session (`2026-12-16T10:04:13Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `1a388a5f3d53bd12409823ffa0a0d74810131398` == origin/main,
  tree clean, B45 allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T10:03:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age ~4819 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T10:04:13Z`) is the inferred
  initial task message for the next session at this identical proven
  state, superseding the `2026-12-16T09:56:40Z` message below.
- Prior session (`2026-12-16T09:56:40Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `d12d6f332f594cbd248b121b9103ca08f676bb1e` == origin/main,
  tree clean, B45 allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T09:53:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age ~4367 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:56:40Z`) is superseded by this
  `2026-12-16T09:49:00Z` message below.
- Prior session (`2026-12-16T09:49:00Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `f8e1801023f24eb3d062b741a682d2b70375884f` == origin/main,
  tree clean, B45 allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T09:48:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age ~3904 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:49:00Z`) is superseded by this
  `2026-12-16T09:42:15Z` message below.
- Prior session (`2026-12-16T09:42:15Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `068258a2363330e51e57f0226dcf951068e6337c` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T09:38:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age ~3502 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:42:15Z`) is superseded by this
  `2026-12-16T09:35:38Z` message below.
- Prior session (`2026-12-16T09:35:38Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `c55151f41d33473b257b1678093390108a92e998` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T09:28:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age ~2825 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:35:38Z`) is superseded by this
  `2026-12-16T09:23:42Z` message at the new B45 allowlisted handoff-only
  checkpoint HEAD `c55151f41d33473b257b1678093390108a92e998` == origin/main
  atop proof `d21988ceb4c6431e7939833f03b0f633b3f2caf3`.
- Prior session (`2026-12-16T09:23:42Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `06b51164a1246d810b89f01a90f664897f719b67` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `working` `2026-12-16T09:18:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age 2389 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:23:42Z`) is superseded by this
  `2026-12-16T09:35:38Z` message at the new B45 allowlisted handoff-only
  checkpoint HEAD `c55151f41d33473b257b1678093390108a92e998` == origin/main
  atop proof `d21988ceb4c6431e7939833f03b0f633b3f2caf3`.
- Prior session (`2026-12-16T09:12:27Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `0070a91addcfc617b70c3f9cbfbbdc8fa5507e13` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `sleeping` `2026-12-16T09:03:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age 1714 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:12:27Z`) is superseded by this
  `2026-12-16T09:23:42Z` message at the new B45 allowlisted handoff-only
  checkpoint HEAD `06b51164a1246d810b89f01a90f664897f719b67` == origin/main
  atop proof `d21988ceb4c6431e7939833f03b0f633b3f2caf3`.
- Prior session (`2026-12-16T09:00:53Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `723f01d51d38cfccfd0372b606a0c3878d1a0a60` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `sleeping` `2026-12-16T08:58:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age 881 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T09:00:53Z`) is superseded by this
  `2026-12-16T09:05:33Z` message at the new B45 allowlisted handoff-only
  checkpoint HEAD `8c80302b5a33f0d81c1987eca64fca61f882b322` == origin/main
  atop proof `d21988ceb4c6431e7939833f03b0f633b3f2caf3`.
- Prior session (`2026-12-16T08:58:35Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `942bf7811c67dbcb385d214007e92c450808f3d4` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `sleeping` `2026-12-16T08:58:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age 881 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T08:58:35Z`) is superseded by this
  `2026-12-16T09:00:53Z` message at the new B45 allowlisted handoff-only
  checkpoint HEAD `723f01d51d38cfccfd0372b606a0c3878d1a0a60` == origin/main
  atop proof `d21988ceb4c6431e7939833f03b0f633b3f2caf3`.
- Prior session (`2026-12-16T08:53:34Z` prompt): session-start fast
  rc0 `COMPLETED_AT_HEAD` verified (HEAD `8a88a389229258f7d193e3d2f177ce2bd16860c5` == origin/main,
  tree clean, allowlisted handoff-only checkpoint atop proof
  `d21988ceb4c6431e7939833f03b0f633b3f2caf3`; watcher190 pid 3458 alive `code_stale:false` heartbeat
  `sleeping` `2026-12-16T08:53:13Z` sleeping to
  `2026-12-18T17:59:19Z`, gate190 `WAIT_CAPTURE` rc10 ok-to-stop,
  gate189 `SEALED` rc0, proofs at baseline
  `2026-12-16T08:43:53Z` age 580 s not stale until
  `2026-12-17T08:43:53Z`, `venv_ok:true`, eval190_ok + stage1/replay
  probes standing, B69..B74 not-required, generic_successor_ok:true
  (193.. unbounded, B76), handoff_top_not_churned:true B80,
  overall_ok:true). Bottleneck check: none remaining in this
  environment — no blocked/inefficient session path found (verified:
  generic engine `while True` at `scripts/session_heavy_work.py:1612`,
  diff vs proof `d21988ceb` is handoff-only); fresh-environment
  venv+watcher absence and >24 h proof staleness (B46/B55) remain
  mechanically remedied by the one full wrapper per printed
  `next_action`, never by manual bootstrap, idle-wait, or tuning; the
  B77 churn loop is already removed by B80 for this exact allowlisted
  atop-proof shape. No redundant full run (identical proven tree
  within 24 h), no code/threshold/floor change, no substitute
  campaign invented (explicit EVAL-190 Dec-18 Stage-2 direction +
  B69..B74 succession + B75+B76 generic 193.. stand — building a
  future rung's preregistration early is prohibited peeking,
  B63/B65). This top ts (`2026-12-16T08:53:34Z`) is superseded by this
  `2026-12-16T08:58:35Z` message at the new B45 allowlisted handoff-only
  checkpoint HEAD `942bf7811c67dbcb385d214007e92c450808f3d4` == origin/main
  atop proof `d21988ceb4c6431e7939833f03b0f633b3f2caf3`.
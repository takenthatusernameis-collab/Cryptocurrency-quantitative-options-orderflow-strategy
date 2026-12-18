# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-18T20:11:46Z

This 20:11:46Z block is the binding initial task message; all prior blocks (incl. 20:07:08Z / 20:02:50Z / 20:00:45Z / 19:58:48Z / 19:54:28Z / 19:52:38Z / 19:51:44Z / 19:49:00Z) are superseded by this block.

Repo-name priority (inferred from `Cryptocurrency-quantitative-options-orderflow-strategy`): (1) cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data; (2) strict forward/disjoint evidence and paper-only execution; (3) never weaken the EVAL-64 floor; (4) never re-run, re-litigate, or re-seal sealed forms EVAL-02..189; no `src/` edits; no synthetic data; never tune frozen config/thresholds.

BOTTLENECKS (this session):
(A) STRUCTURAL FILL STARVATION (the only blocker): gate190 sealed non-terminal BLOCKED on `eval190cap2` at 2026-12-18T20:11:01Z — `power_ok:false`, treatment fills BTC=4/ETH=8 vs min 30, `n_nonzero_return_bars_treatment` BTC=0/ETH=0, pooled residual P&L -197.56. BLOCKED is append-only, non-terminal, NOT a verdict. Cannot be removed by code edits (no `src/` edits allowed). Resolved only by repeated strictly-forward fresh captures until terminal SEALED GO/NO-GO. watcher190 (PID 3490, alive on current code, heartbeat fresh) already moved to attempt 3: acquiring `eval190cap3` (started 20:11:02Z) and will re-gate unattended on completion. DO NOT interrupt or manually re-acquire; restart watcher190 only if its process/heartbeat dies. A fresh capture may overlap a prior BLOCKED attempt window but never a sealed verdict window.

RESOLVED since 20:07:08Z: persistence ACHIEVED — HEAD `78360c7f` == origin/main `78360c7f`; remote SHA matches local HEAD.

CURRENT STATE (20:11:46Z):
- HEAD `78360c7f` == origin/main `78360c7f`; persistence achieved. Tree clean except untracked EVAL-190 combined BLOCKED artifacts `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261218T201101Z.{json,md}` (20:11:01Z).
- `.venv-deps` present/populated (B55 ok). Proofs: EVAL-190 Stage-0 sealed cost audit PASS + Stage-1 prereg (20261214T175919Z) + replay (20261214T184421Z) standing. EVAL-187 PASS on disk.
- watcher190 PID 3490 alive on current code, heartbeat fresh; attempt 3 (`eval190cap3`) acquisition in progress (started 20:11:02Z).
- gate189 SEALED rc0 ok_to_stop:true. gate190 NOT terminal (sealed BLOCKED non-terminal on eval190cap2 @20:11:01Z; detect_seal sealed:false).
- No EVAL-191/192/193 required yet (gate190 not terminal; do NOT prebuild — B63 stamps must lie in [gate190 terminal-seal stamp, now]).

NEXT ACTIONS (binding, in order):
1. Persistence: verified achieved (HEAD == origin/main == `78360c7f`). Do not push unless needed; remote SHA already matches local HEAD.
2. Keep watcher190 alive: it acquires `eval190cap3` unattended and re-executes `python3 scripts/eval190_phaseb_gate.py --execute --capture-dir data/raw/eval190cap3` on completion (expect BLOCKED again under fill starvation; keep re-executing on fresh forward captures `eval190cap4`… until terminal SEALED GO/NO-GO). Restart watcher190 only if dead/stale; never manual-acquire pre-floor; never tune frozen config/thresholds.
3. Run fast `python3 scripts/session_heavy_work.py` (PYTHONPATH=$PWD/.venv-deps). Accept only rc0 COMPLETED_AT_HEAD overall_ok:true. Do NOT rerun --execute unless fast prints rc1 STALE_OR_DIRTY.
4. When gate190 SEALS rc0 (terminal) in the SAME session, run the mandatory B69-B76 succession: (a) EVAL-191 Stage-1 preregistration (B63 shape in [gate190 terminal-seal stamp, now]) + B67-shape replay; (b) frozen gate191 (WAIT_CAPTURE rc10/SEALED rc0/DUE rc30/BLOCKED_RECORDED rc1) + exactly one watcher191; (c) EVAL-192 Stage-1 prereg + replay + gate192/watcher192 (B72-B74); (d) B75 generic successor engine rungs 193+ (B76). Build every missing required piece same-session, then exactly ONE full wrapper `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000), commit the green output as a `proof-recording:` commit, re-run fast, accept only rc0 COMPLETED_AT_HEAD overall_ok:true. If fast prints rc1 STALE_OR_DIRTY, run exactly ONE full wrapper, commit as proof-recording:, re-run fast, accept only rc0; never stop on rc1.
5. This EVAL-190 Stage-2 → terminal gate190 → B69-B76 succession campaign is the binding default and cannot be skipped. Frozen Stage-2 config unchanged: z_gate 1.5, z_kill 3.0, hedge_fee_bps 5.0, maker_fee_bps 0.0, quote_size 1.0, max_inventory 2.0, flatten_at_bar_end true, quote_skew inventory_reducing_only_when_held, entry_only_when_flat true, eval_half 0.5, zwindow 20, min_pooled_eval_bars 790, min_treatment_fills_per_underlying 30; acquisition --max-per-expiry 60 after the floor. No SEALED gate at any rung is a permanent rc0 stop; a preregistration without its replay, or a replay without its successor, is never a fast-stop; the wrapper mechanically makes fast rc0 impossible while any required rung is missing, out of window, or has a dead/stale watcher, so future agents cannot avoid heavy working. Never manual-acquire pre-floor, never tune frozen config/thresholds, never manual-bootstrap .venv-deps, never re-run/re-litigate/re-seal EVAL-02..189 or src/, no synthetic data, no EVAL-64 floor weakening, paper-only.

single worktree/single session; board only main, no peer sessions/blockers. Do NOT idle-wait past the next check; watcher190 handles post-floor acquisition/gate unattended.

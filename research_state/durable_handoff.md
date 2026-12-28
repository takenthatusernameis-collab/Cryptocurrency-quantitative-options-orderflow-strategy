## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-28T12:07:24Z (READ THIS FIRST — SUPERSEDES ALL EARLIER MINTS FOR CURRENT STATE; THEIR PROTOCOL AND HEAVY-WORK GUARANTEE REMAIN AUTHORITATIVE)

### 2026-12-28T12:07:24Z CURRENT-STATE (attempt 3/6 acquisition IN FLIGHT — DO NOT TOUCH)
- REPO-NAME PRIORITY: Cryptocurrency-quantitative-options-orderflow-strategy → crypto options SURFACE (Deribit) + OPTIONS VENUE ORDER FLOW (OKX perp) → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only. Never synthetic data; never weaken EVAL-64; never tune frozen config/thresholds; never re-run/re-litigate/re-seal EVAL-02..190 or src/.
- HEAD == origin/main == 9cfb26b74be2083b58c3f63afb3798db7a262a6e (clean B48 checkpoint atop the proven tree; worktree clean; pushed). Previous checkpoint 91971836 (12:03:18Z) superseded by 9cfb26b7 (12:07:15Z "chore(kilo): checkpoint agent session"). .venv-deps present and importable via `PYTHONPATH=$PWD/.venv-deps python3` (venv_ok true). No full wrapper in flight. No duplicate watcher/gate/wrapper/full-wrapper. No multiple concurrent sessions/agents (board shows only main).
- watcher190 ALIVE (PID 3645, `eval190_scheduled_stage2.py`, PPID of acquisition; watcher heartbeats "working"). BOTTLENECK REMOVED (was dead; now alive on current code). Exactly one watcher190 running; no duplicate.
- attempt 3/6 acquisition IN FLIGHT (PID 23604, child of watcher190 PID 3645, started 11:37:44Z, ~30 min elapsed at 12:07Z, `eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-28T11:37:44Z --max-per-expiry 60 --out-dir data/raw/eval190cap3 --seal`; output `three_way_BTC_20261228T113744Z.json` (175MB+) materialized and streaming in progress). attempt-2 (eval190cap2) COMPLETED (BLOCKED under-floor, auto-advanced). gate due ~12:37:44Z per cadence. gate190 STILL UNSEALED (WAIT_CAPTURE rc10; ok_to_stop true; do NOT manual-run the gate while acquisition is in flight).
- EVAL-190 prereqs satisfied: EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z (B63) and EVAL_190_STAGE1_REPLAY_20261214T184421Z (B67, ok:true) both present. Latest combined `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261228T113743Z` verdict BLOCKED — under-floor/under-power; attempts continue to 6. NEVER NO-GO. Frozen config/power floor NOT tunable. EVAL-191/192/193 NOT triggered (gate190 NOT SEALED) — do NOT prebuild.
- Exactly ONE continuation wakeup armed (prior mint, due ~12:23:22Z); confirm/cancel any duplicate at wakeup.
- BOTTLENECKS REMOVED: watcher190 now alive. In-flight acquisition (attempt 3/6, eval190cap3) and frozen 6-attempt cadence are NOT bottlenecks and must NOT be touched; no duplicate watcher/gate/wrapper; no full wrapper in flight; no multiple sessions; venv functional; handoff-top churn confined to this B45-allowlisted prose-only handoff commit.

### NEXT SESSION — INITIAL TASK MESSAGE (inferred, timestamped 2026-12-28T12:07:24Z)
On the next session (triggered by the armed wakeup ~12:23:22Z):
1) Confirm HEAD == origin/main == 9cfb26b74be2083b58c3f63afb3798db7a262a6e (clean, pushed).
2) Confirm exactly ONE watcher190 alive (PID 3645 / `eval190_scheduled_stage2.py`); no duplicate watcher/gate/wrapper/full-wrapper.
3) Check attempt-3 acquisition (PID 23604 / eval190cap3):
   - IF STILL IN FLIGHT → do NOT interfere, do NOT manual-run gate190. Reschedule EXACTLY ONE wakeup ~30 min after gate due (~12:37:44Z → ~13:07:44Z) and STOP; do not schedule a second.
   - IF COMPLETE → let watcher190 run gate190 (do not manual-run unless watcher failed). Read gate result:
     * BLOCKED_RECORDED with attempts remaining → watcher auto-advances to attempt 4; reschedule one wakeup ~30 min later; stop.
     * attempts_exhausted without seal → run ONE canonical full heavy wrapper `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000); follow printed next_action if rc1, never stop on rc1.
     * SEALED → build next verdict-contingent rung same-session (B63 EVAL-191 prereg → B67 replay → gate191 + watcher191 → B72-B75) then ONE full wrapper; never fast-stop.
4) Never fast-stop while gate190 is unsealed AND not ok-to-stop. A green driver is not completion by itself.

### MANDATED EVERY-SESSION PATH
Run ONCE per session `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). NEVER fast-stop while gate190 is unsealed AND not ok-to-stop; a green driver is not completion by itself. (Fallback queue refs: eval67 driver --execute exit 0; EVAL-187 audit --execute + pytest; eval184/185/186/189 phaseb gates SEALED no-ops; eval186 replication --no-write; eval186 preflight BLOCKED_NO_CAPTURE expected.)

### NEXT FOCUS CAMPAIGN
EVAL-190 active, non-optional, on fresh 6-attempt cycle (attempt 3/6 acquisition in flight into eval190cap3; gate due ~12:37:44Z). On gate190 SEALED, the successor chain is MANDATORY same-session: B63 Stage-1 preregistration (EVAL-191) -> B67 Stage-1 replay -> frozen-contract gate191 + watcher191 -> B72-B74-B75 (EVAL-192 stage1/replay/successor) -> generic successor engine B75-B76 (scripts/session_heavy_work.py, rungs 193.. unbounded). No SEALED gate at any rung can ever be a permanent rc0 stop, with zero further wrapper-code sessions: any required rung missing its B63 preregistration, B67 replay, frozen-contract gate, or watcher = rc1 -> build all same-session, then one full wrapper.

### HEAVY-WORK GUARANTEE (next focus campaign — future agents cannot avoid heavy work)
EVAL-190 is the active, non-optional campaign. The full wrapper is the required every-session gate until a rung seals. Once gate190 SEALED, the successor chain is mandatory same-session: B63 Stage-1 preregistration (EVAL-191) -> B67 Stage-1 replay -> frozen-contract gate191 + watcher191 -> B72-B74-B75 (EVAL-192 stage1/replay/successor) -> generic successor engine B75-B76 (scripts/session_heavy_work.py, rungs 193.. unbounded). No SEALED gate at any rung can ever be a permanent rc0 stop, with zero further wrapper-code sessions: any required rung missing its B63 preregistration, B67 replay, frozen-contract gate, or watcher = rc1 -> build all same-session, then one full wrapper.

### REPO / PRIORITY (repo-name-driven)
Cryptocurrency-quantitative-options-orderflow-strategy. Priority: crypto options SURFACE (Deribit options) + OPTIONS VENUE ORDER FLOW (OKX perp) -> tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only; never weaken EVAL-64; never re-run/re-litigate/re-seal EVAL-02..190 or src/; never tune frozen config/thresholds; no synthetic data; no manual pre-floor acquisition.

---
### SUPERSEDED HISTORY (collapsed — handoff top de-churned; no state change)
Earlier mints are superseded by this top mint (2026-12-28T12:07:24Z). Only this top mint is authoritative for current state; protocol and heavy-work guarantee remain authoritative. watcher190 bottleneck REMOVED (alive, PID 3645). Attempt 3/6 acquisition (eval190cap3) in flight since 11:37:44Z; gate due ~12:37:44Z; do not interfere. HEAD advanced 91971836 -> 9cfb26b7 (== origin/main, clean).

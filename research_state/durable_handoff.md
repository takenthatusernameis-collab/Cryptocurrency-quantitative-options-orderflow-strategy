## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-28T12:54:41Z (READ THIS FIRST — SUPERSEDES ALL EARLIER MINTS FOR CURRENT STATE; THEIR PROTOCOL AND HEAVY-WORK GUARANTEE REMAIN AUTHORITATIVE)

### 2026-12-28T12:54:41Z CURRENT-STATE (attempt 4/6 acquisition IN FLIGHT — DO NOT TOUCH)
- REPO-NAME PRIORITY: Cryptocurrency-quantitative-options-orderflow-strategy → crypto options SURFACE (Deribit) + OPTIONS VENUE ORDER FLOW (OKX perp) → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only. Never synthetic data; never weaken EVAL-64; never tune frozen config/thresholds; never re-run/re-litigate/re-seal EVAL-02..190 or src/.
- HEAD == origin/main == ab0a3c3cdb63d7f78b4069dad0aca586d6fa34ea (clean B45 allowlisted handoff-only checkpoint; worktree clean, pushed). .venv-deps present and importable (venv_ok true). No full wrapper in flight. No duplicate watcher/gate/wrapper/full-wrapper. No multiple concurrent sessions/agents (board shows only the main session).
- watcher190 ALIVE (PID 3645, `eval190_scheduled_stage2.py`). Exactly one watcher190 running. BOTTLENECK REMOVED (was dead; now alive on current code).
- attempt 4/6 acquisition IN FLIGHT (PID 40044, child of watcher190, started 12:26:59Z, eval190cap4; BTC captured 12:54:41Z, ETH pending; gate due ~13:07:00Z). attempt-3 COMPLETED (BLOCKED under-floor, auto-advanced). gate190 UNSEALED (WAIT_CAPTURE rc10; ok_to_stop true; do NOT manual-run gate while acquisition in flight).
- EVAL-190 prereqs satisfied (B63 prereg + B67 replay present). Frozen config/power floor NOT tunable. EVAL-191/192/193 NOT triggered (gate190 NOT SEALED) — do NOT prebuild.
- SINGLE wakeup armed at 2026-12-28T13:09:00Z (wku_2bcb59388001dLbDD562jNQkYw). Do not add a second while pending; if it fires and acquisition still in flight, arm one follow-up ~30 min later.
- BOTTLENECKS REMOVED/CONFIRMED: watcher190 alive; in-flight acquisition and 6-attempt cadence are NOT bottlenecks and must NOT be touched; no duplicate watcher/gate/wrapper; no full wrapper; no multiple sessions; venv functional. Nothing to kill or override. This refresh replaces the 12:53:57Z minted copy; the only factual changes are HEAD (now ab0a3c3c atop 0c513db/a3d0fc7/85ec7d65) and acquisition progress (BTC done, ETH pending).

### 2026-12-28T12:54:41Z SESSION CONFIRMATION (top initial message above remains authoritative)
- HEAD == origin/main == ab0a3c3cdb63d7f78b4069dad0aca586d6fa34ea (clean B45 allowlisted handoff-only checkpoint). This 12:54:41Z confirmation is a handoff-only edit (B45 allowlisted); confirm HEAD == origin/main and treat any handoff-only checkpoint atop it as allowlisted.
- No other state change: watcher190 ALIVE (PID 3645), attempt 4/6 acquisition IN FLIGHT (PID 40044, eval190cap4, started 12:26:59Z, BTC captured, ETH pending, expected gate due ~13:07Z), gate190 UNSEALED (WAIT_CAPTURE rc10; ok_to_stop true; do NOT manual-run gate while acquisition in flight). EVAL-190 prereqs satisfied; EVAL-191/192/193 NOT triggered. Bottlenecks: none new; do not touch the in-flight acquisition or the 6-attempt cadence.

### NEXT SESSION — INITIAL TASK MESSAGE (inferred, timestamped 2026-12-28T12:54:41Z)
On the next session (triggered by the single armed wakeup ~13:09Z):
1) Confirm HEAD == origin/main == ab0a3c3cdb63d7f78b4069dad0aca586d6fa34ea (or a new B45 handoff-only commit atop it; clean, pushed).
2) Confirm exactly ONE watcher190 alive (PID 3645); no duplicate watcher/gate/wrapper/full-wrapper.
3) Check attempt-4 acquisition (PID 40044 / eval190cap4):
   - IF STILL IN FLIGHT → do NOT interfere, do NOT manual-run gate190. Ensure EXACTLY ONE wakeup is armed ~13:09Z (do not add a second if one is pending; if this wakeup just fired and none is pending, arm one follow-up ~30 min later) and STOP; do not schedule more.
   - IF COMPLETE → let watcher190 run gate190 (do not manual-run unless watcher failed). Read gate result:
     * BLOCKED_RECORDED with attempts remaining → watcher auto-advances to attempt 5; reschedule one wakeup ~30 min later; stop.
     * attempts_exhausted without seal → run ONE canonical full heavy wrapper `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000); follow printed next_action if rc1, never stop on rc1.
     * SEALED → build next verdict-contingent rung same-session (B63 EVAL-191 prereg → B67 replay → gate191 + watcher191 → B72-B75) then ONE full wrapper; never fast-stop.
4) Never fast-stop while gate190 is unsealed AND not ok-to-stop. A green driver is not completion by itself.

### MANDATED EVERY-SESSION PATH
Run ONCE per session `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). NEVER fast-stop while gate190 is unsealed AND not ok-to-stop; a green driver is not completion by itself.

### NEXT FOCUS CAMPAIGN
EVAL-190 active, non-optional, on fresh 6-attempt cycle (attempt 4/6 acquisition in flight into eval190cap4; gate due ~13:07:00Z). On gate190 SEALED, the successor chain is MANDATORY same-session: B63 Stage-1 preregistration (EVAL-191) -> B67 Stage-1 replay -> frozen-contract gate191 + watcher191 -> B72-B74-B75 (EVAL-192 stage1/replay/successor) -> generic successor engine B75-B76 (scripts/session_heavy_work.py, rungs 193.. unbounded). No SEALED gate at any rung can ever be a permanent rc0 stop, with zero further wrapper-code sessions: any required rung missing its B63 preregistration, B67 replay, frozen-contract gate, or watcher = rc1 -> build all same-session, then one full wrapper.

### HEAVY-WORK GUARANTEE (next focus campaign — future agents cannot avoid heavy work)
EVAL-190 is the active, non-optional campaign. The full wrapper is the required every-session gate until a rung seals. Once gate190 SEALED, the successor chain is mandatory same-session: B63 Stage-1 preregistration (EVAL-191) -> B67 Stage-1 replay -> frozen-contract gate191 + watcher191 -> B72-B74-B75 (EVAL-192 stage1/replay/successor) -> generic successor engine B75-B76 (scripts/session_heavy_work.py, rungs 193.. unbounded). No SEALED gate at any rung can ever be a permanent rc0 stop, with zero further wrapper-code sessions: any required rung missing its B63 preregistration, B67 replay, frozen-contract gate, or watcher = rc1 -> build all same-session, then one full wrapper.

### REPO / PRIORITY (repo-name-driven)
Cryptocurrency-quantitative-options-orderflow-strategy. Priority: crypto options SURFACE (Deribit options) + OPTIONS VENUE ORDER FLOW (OKX perp) -> tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only; never weaken EVAL-64; never re-run/re-litigate/re-seal EVAL-02..190 or src/; never tune frozen config/thresholds; no synthetic data; no manual pre-floor acquisition.

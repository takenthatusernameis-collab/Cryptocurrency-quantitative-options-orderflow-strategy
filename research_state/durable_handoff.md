## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T08:12:00Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T08:11:06Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T08:11:06Z)
- Proof-recording commit `4ff369894c9658beb9e9d2f9a3d2bf4658a915a9` (last non-prose change); B45 handoff checkpoint `51d3988e54a01f77995f629fe41c56ff3098d6cd` (handoff-only atop `23972bfbd4ab3433ac291191daa168b356b575cd`) is HEAD == `origin/main` clean before this refresh. This refresh is a prose-only B45 edit atop `51d3988`, committed as the session checkpoint (clean tree). Executed code is identical to the proven tree (handoff-only diffs since proof `4ff36989`); no `src/`/script/proof changes.
- `.venv-deps` PRESENT. watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat 08:06:41Z (next ~08:11:41Z), max_attempts 6.
- Attempt 3 COMPLETE and GATED (BLOCKED non-terminal): COMBINED 074826Z (power_ok False, ETH 0 fills) — frozen experiment outcome, not a defect; watcher triggered attempt 4.
- Attempt 4 IN FLIGHT pid 65032 into `data/raw/eval190cap4` (`scripts/eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T07:48:27Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap4 --seal`), started 07:48:27Z, ~23 min elapsed at 08:11:06Z, expected ~08:50Z; BTC/ETH pending — NOT done; `data/raw/eval190cap4/` not yet present. Do NOT kill/duplicate.
- gate190 NOT SEALED. No sealed COMBINED; no `gate_execute_done` rc0; no COMBINED for cap4 yet.
- Multiple attempts (1-4) are one watcher retry chain, not concurrent sessions. Historical BLOCKED COMBINEDs (20261218T194234Z..20261225T074826Z) are frozen Stage-2 outcomes (power/ETH-fill failures), not active sessions. Never re-run, re-litigate, re-seal, or delete them. Only one watcher190 and one acquisition are active; no concurrent wrapper/gate and no extra git worktree (single worktree on main).
- Bottlenecks: NONE removable at process level (watcher alive, acquisition running unattended, no concurrent wrapper/gate). Binding constraint is the EVAL-190 power failure / data-availability (frozen experiment outcome, recurring across caps) plus the ~62 min acquisition window — NOT removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures; do NOT fast-stop while non-terminal.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T08:12:00Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

LIVE STATE: proof commit `4ff36989`; HEAD/B45 checkpoint `51d3988` == origin/main clean before this refresh (handoff-only atop `23972bfbd`); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 08:06:41Z, max_attempts 6); attempt 3 gated BLOCKED non-terminal (COMBINED 074826Z: power_ok False, ETH 0 fills — frozen outcome); attempt 4 acquisition pid 65032 IN FLIGHT into `data/raw/eval190cap4` (started 07:48:27Z, ~23 min elapsed at 08:11:06Z, expected ~08:50Z; NOT done; dir not yet present); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0. Historical BLOCKED COMBINEDs are frozen outcomes, not active sessions. No concurrent wrapper/gate and no extra worktree.

BOTTLENECKS: NONE removable. Do NOT kill/duplicate watcher190 or attempt-4 acquisition. Power failure/data availability is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate, no duplicate watcher/acquisition, no extra worktree; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (proof commit/checkpoint clean; watcher190 alive; venv present; eval190cap4 pid 65032 in flight; gate190 not sealed; no duplicate watcher/acquisition).
2. WAIT for attempt-4 acquisition (~08:50Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat every 5 min). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended (attempts 5-6); never tune; never re-run gate190 --execute on already-gated capture. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). Fast mode only when clean/fresh/terminal and all required successor probes pass.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. Never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED — future agents CANNOT avoid this heavy work)
EVAL-190 terminal seal via watcher190 forward caps (attempt 4 in flight into eval190cap4; attempts 5-6 unattended if needed) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (attempts 1-3 BLOCKED 074826Z; attempt 4 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt. Once gate190 seals, the chain becomes unavoidable: preregistration -> replay -> frozen gate -> exactly one watcher -> full wrapper, repeated per rung, with no permanent rc0 stop at any sealed gate.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 4 acquisition in flight unattended; WAIT for acquisition (~08:50Z) then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended (attempts 5-6), never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T08:10:00Z, superseded by the CURRENT TOP above)
### SUPERSEDED PREVIOUS TOP (2026-12-25T08:06:37Z, superseded by the CURRENT TOP above)
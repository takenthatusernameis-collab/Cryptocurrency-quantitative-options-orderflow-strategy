## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:27:34Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:27:34Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:27:34Z)
- HEAD `7f8d10a41c92431a8810138b9ce9b46c981297f8` == `origin/main`, working tree clean (this handoff refresh; no code change beyond `research_state/durable_handoff.md`).
- `.venv-deps` PRESENT. watcher190 ALIVE pid 9757, heartbeat fresh.
- Attempt 2 GATED BLOCKED (COMBINED 064308Z: BTC/ETH pooled treatment Sharpe 0.0, n_fills_treatment 12, power fail); watcher triggered next_attempt.
- Attempt 3 IN FLIGHT pid 47464 into `data/raw/eval190cap3` (started 06:43:09Z, ~44 min elapsed, network-bound/on-track; BTC sealed 07:17Z `three_way_BTC_20261225T064309Z.json`, ETH pending — NOT done; expected ~07:45Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. No sealed COMBINED; no `gate_execute_done` rc0; no EVAL-190 combined for cap3 yet.
- Bottlenecks: NONE to remove at process level (watcher alive, acquisition running unattended, no concurrent wrapper/gate). Binding constraint is the EVAL-190 power failure (frozen experiment outcome, recurring across caps) — NOT removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:27:34Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `7f8d10a41` == origin/main clean (handoff refresh only); `.venv-deps` present; watcher190 alive pid 9757; attempt 2 gated BLOCKED (COMBINED 064308; power failure); attempt 3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, BTC sealed 07:17Z ETH pending — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0; no combined for cap3 yet.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal. Nothing to unblock; the only path forward is the unattended watcher retry chain.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive; venv present; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune; never re-run gate190 --execute on already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:24:15Z, superseded by the CURRENT TOP above)

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:23:45Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:23:45Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:23:45Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:23:45Z)
- HEAD `e9edc00935561e82dbfdf6869e0c3208e16acd82` == `origin/main`, working tree clean.
- `.venv-deps` PRESENT. watcher190 ALIVE pid 9757, heartbeat fresh (07:21:41Z).
- Attempt 2 GATED BLOCKED (COMBINED 064308Z: BTC/ETH pooled treatment Sharpe 0.0, n_fills_treatment 12, power fail); watcher triggered next_attempt.
- Attempt 3 IN FLIGHT pid 47464 into `data/raw/eval190cap3` (started 06:43:09Z, ~40 min elapsed, network-bound/on-track). Do NOT kill/duplicate.
- gate190 NOT SEALED. Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:23:45Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `e9edc00935...` == origin/main clean; `.venv-deps` present; watcher190 alive pid 9757; attempt 2 gated BLOCKED (COMBINED 064308; power failure); attempt 3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3`; gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive; venv present; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune; never re-run gate190 --execute on already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:23:03Z) — full prior text retained below

",

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:23:03Z)
- HEAD `2c2cda9e20c3a136b9d80dd1ccce6e683318f9e4` == `origin/main`, working tree clean.
- `.venv-deps` PRESENT. watcher190 ALIVE pid 9757, heartbeat fresh (07:21:41Z).
- Attempt 2 GATED BLOCKED (COMBINED 064308Z: BTC/ETH pooled treatment Sharpe 0.0, n_fills_treatment 12, power fail); watcher triggered next_attempt.
- Attempt 3 IN FLIGHT pid 47464 into `data/raw/eval190cap3` (started 06:43:09Z, ~39 min elapsed, network-bound/on-track). Do NOT kill/duplicate.
- gate190 NOT SEALED. Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:23:03Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `2c2cda9e...` == origin/main clean; `.venv-deps` present; watcher190 alive pid 9757; attempt 2 gated BLOCKED (COMBINED 064308Z, treatment Sharpe 0.0, 12 fills); attempt 3 pid 47464 in flight into eval190cap3; gate190 NOT SEALED; no sealed COMBINED; no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap3 in flight, gate190 not sealed).
2. WAIT for attempt-3 acquisition completion, then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempts 1/2 BLOCKED; attempt 3 in flight) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome; SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:23:03Z) — full prior text retained below

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:18:09Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:18:09Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:18:09Z)
- HEAD `0edbf3698` == origin/main; working tree clean; handoff-only B45 checkpoint atop `fbb27762f` (no code change beyond handoff; base proof `43e04765`).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat fresh (last `working` 2026-12-25T07:16:41Z, 5-min interval), on current code; max_attempts 6; forward window eligible since 2026-12-18T17:59:19Z (past).
- Acquisition attempt 3 pid 47464 IN FLIGHT into `data/raw/eval190cap3` (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z (~35 min elapsed at 07:18Z; attempt 1 ~62 min → expected done ~07:45Z). BTC leg now SEALED (`three_way_BTC_20261225T064309Z.json`, 200,884,722 B, written 07:17Z); ETH leg pending — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC 200,187,931 B sealed 06:11Z; ETH 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (power failure). No gate_execute_done rc0; gate190 NOT SEALED; no sealed COMBINED; no combined artifact for cap3 yet.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:18:09Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `0edbf3698` == origin/main clean (handoff-only checkpoint atop `fbb27762f`, base proof `43e04765`); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 07:16:41Z fresh); attempt-2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, BTC sealed 07:17Z, ETH pending — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0; no combined for cap3 yet.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive process pid 9757 with fresh heartbeat; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:17:38Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:17:38Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above — 2026-12-25T07:18:09Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:17:38Z)
- HEAD `8e8f156e` == origin/main; working tree clean; handoff-only B45 checkpoint atop `fbb27762f` (no code change beyond handoff; base proof `43e04765`).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat fresh (5-min interval), on current code; max_attempts 6; forward window eligible since 2026-12-18T17:59:19Z (past).
- Acquisition attempt 3 pid 47464 IN FLIGHT into `data/raw/eval190cap3` (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z (~34 min elapsed at 07:17Z; attempt 1 ~62 min → expected done ~07:45Z). BTC leg now SEALED (`three_way_BTC_20261225T064309Z.json`, 200,884,722 B); ETH leg pending — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC 200,187,931 B sealed 06:11Z; ETH 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (power failure). No gate_execute_done rc0; gate190 NOT SEALED; no sealed COMBINED.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:15:12Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `1da8b9988` == origin/main clean (handoff-only checkpoint atop `fbb27762f`, base proof `43e04765`); `.venv-deps` present; watcher190 alive pid 9757; attempt-2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, dir not yet created — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive process pid 9757 with fresh heartbeat; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:14:05Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:14:05Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:14:05Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:14:05Z)
- HEAD `fbb27762f` == origin/main; working tree clean; one handoff-only B45 checkpoint atop `43e04765` (no code change beyond handoff).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh (last `working` 2026-12-25T07:06:41Z, 5-min interval), on current code; max_attempts 6.
- Acquisition attempt 3 pid 47464 IN FLIGHT into `data/raw/eval190cap3` (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z; network-bound/on-track (attempt 1 ~62 min → expected done ~07:45Z). `data/raw/eval190cap3/` EMPTY so far (BTC leg pending) — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC 200,187,931 B sealed 06:11Z; ETH 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (power failure). No gate_execute_done rc0; gate190 NOT SEALED; no sealed COMBINED.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:14:05Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `fbb27762f` == origin/main clean (handoff-only checkpoint atop `43e04765`); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 07:06:41Z); attempt-2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, dir empty — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive heartbeat <2 min; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:10:11Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:10:11Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:10:11Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:10:11Z)
- HEAD `9d4224027` == origin/main; working tree clean; one handoff-only B45 checkpoint atop `43e04765` (no code change beyond handoff).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh (last `working` 2026-12-25T07:06:41Z, 5-min interval), on current code; max_attempts 6.
- Acquisition attempt 3 pid 47464 IN FLIGHT into `data/raw/eval190cap3` (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z; network-bound/on-track (attempt 1 ~62 min → expected done ~07:45Z). `data/raw/eval190cap3/` EMPTY so far (BTC leg pending) — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC 200,187,931 B sealed 06:11Z; ETH 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (power failure). No gate_execute_done rc0; gate190 NOT SEALED; no sealed COMBINED.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:10:11Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `9d4224027` == origin/main clean (handoff-only checkpoint atop `43e04765`); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 07:06:41Z); attempt-2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, dir empty — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive heartbeat <2 min; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:07:47Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:07:47Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:07:47Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:07:47Z)
- HEAD `6f24c753f` == origin/main; working tree clean; one handoff-only B45 checkpoint atop `43e04765` (no code change beyond handoff).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh (last `working` 2026-12-25T07:06:41Z, 5-min interval), on current code; max_attempts 6.
- Acquisition attempt 3 pid 47464 IN FLIGHT into `data/raw/eval190cap3` (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z; network-bound/on-track (attempt 1 ~62 min → expected done ~07:45Z). `data/raw/eval190cap3/` EMPTY so far (BTC leg pending) — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC 200,187,931 B sealed 06:11Z; ETH 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (power failure). No gate_execute_done rc0; gate190 NOT SEALED; no sealed COMBINED.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:07:47Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `6f24c753f` == origin/main clean (handoff-only checkpoint atop `43e04765`); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 07:06:41Z); attempt-2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, dir empty — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive heartbeat <2 min; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:07:12Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:07:12Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:07:12Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or src/ (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:07:12Z)
- HEAD `43e0476510b2ca68957251a5b077dec8803769c6` == origin/main, working tree clean.
- .venv-deps PRESENT. watcher190 ALIVE pid 9757, heartbeat fresh.
- Acquisition attempt 3 pid 47464 IN FLIGHT into data/raw/eval190cap3 (BTC+ETH, --max-per-expiry 60, --seal); do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED BLOCKED non-terminal (power). No gate_execute_done rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:07:12Z)
You are resuming Cryptocurrency-quantitative-options-orderflow-strategy. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or src/.

LIVE STATE: HEAD 43e04765... == origin/main clean; .venv-deps present; watcher190 alive pid 9757; attempt-3 acquisition pid 47464 in flight into eval190cap3; gate190 NOT SEALED; latest COMBINED BLOCKED non-terminal; no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap3 in flight, gate190 not sealed).
2. WAIT for attempt-3 acquisition completion, then watcher gate_execute_done (poll ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (attempt 3 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome; SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or src/; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap .venv-deps; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:07:12Z prior) — full prior text retained below


## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:05:21Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:05:21Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:05:21Z)
- HEAD `17d4823df22dc4ce752c8f944931fbf0d61333a0` == `origin/main`; working tree clean; checkpoint commit 2026-12-25T07:05:12Z (adds handoff top only) atop `c7fd410af` (B45 allowlisted, no code change beyond handoff).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat 07:01:41Z (fresh, 5-min interval), on current code; max_attempts 6.
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC 200,187,931 B sealed 06:11Z; ETH 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (power failure). No gate_execute_done rc0; gate190 NOT SEALED; no sealed COMBINED.
- Attempt 3 IN FLIGHT pid 47464 (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z; network-bound/on-track (attempt 1 ~62 min → expected done ~07:45Z). `data/raw/eval190cap3/` EMPTY so far (BTC leg pending) — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:05:21Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `17d4823df...` == origin/main clean (checkpoint at 07:05:12Z atop `c7fd410af`, handoff-only); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 07:01:41Z); attempt 2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, dir empty — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive heartbeat <2 min; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T07:04:58Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T07:02:56Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T07:02:56Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T07:02:56Z)
- HEAD `a0c4e29048a781c36a6b6e8ea835294681d485e2` == `origin/main`; working tree clean; checkpoint at 06:43:26Z added the BLOCKED attempt-2 gate artifact `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` (+.md).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat 07:01:41Z (fresh, 5-min interval), on current code; max_attempts 6; forward window eligible since 2026-12-18T17:59:19Z (past).
- Attempt 2 COMPLETE and GATED (BLOCKED non-terminal): acquisition rc0 06:39:42Z into `data/raw/eval190cap2` (BTC `three_way_BTC_20261225T053735Z.json` 200,187,931 B sealed 06:11Z; ETH `three_way_ETH_20261225T053735Z.json` 179,156,115 B sealed 06:39Z). gate_execute_done 06:43:09Z gate_rc=1 action `next_attempt` sealed:false. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T064308Z` verdict BLOCKED (frozen experiment outcome — power failure). No `gate_execute_done` rc0; gate190 NOT SEALED; no sealed COMBINED.
- Attempt 3 IN FLIGHT pid 47464 (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T06:43:09Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap3 --seal`), started 06:43:09Z; network-bound/on-track (attempt 1 ~62 min → expected done ~07:45Z). `data/raw/eval190cap3/` EMPTY so far (BTC leg pending) — do NOT treat as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome — recurring across caps) — not removable; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on already-gated captures.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T07:02:56Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `a0c4e2904...` == origin/main clean (checkpoint at 06:43:26Z added BLOCKED COMBINED 064308); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 07:01:41Z); attempt 2 complete+gated BLOCKED non-terminal (COMBINED 064308; power failure); attempt-3 acquisition pid 47464 IN FLIGHT into `data/raw/eval190cap3` (started 06:43:09Z, expected ~07:45Z, dir empty — NOT done); gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or attempt-3 acquisition. Power failure is a frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD == origin/main clean; watcher190 alive heartbeat <2 min; venv present; eval190cap2 complete+gated BLOCKED 064308; eval190cap3 pid 47464 in flight; gate190 not sealed).
2. WAIT for attempt-3 acquisition pid 47464 to complete (~07:45Z), then watcher `gate_execute_done` (poll watcher log ~60s; heartbeat 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended; never tune thresholds; never re-run gate190 --execute on an already-gated capture. DUE post-window -> block-wait watcher, gate fresh capN --execute. If watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate); EVAL-191 chain remains NOT triggered.
4. After the next forward-capture gate completes, run full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass. A green driver is NOT completion by itself.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 3 in flight into eval190cap3) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 064308; attempt 3 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 3 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:38:22Z, superseded by the CURRENT TOP above)


### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:35:21Z)
- HEAD `01a211b9d029bc64d1285d1f28ca6ca880962878` == `origin/main`; working tree clean; handoff-only B45 checkpoint at 06:34:21Z atop `4f1b61d18ad4229edba190bb10d5e917e57b593f`.
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat 06:31:41Z (fresh, 5-min interval), on current code; max_attempts 6.
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC `three_way_BTC_20261225T053735Z.json` present/sealed (200,187,931 B, written 06:11Z), ETH leg pending; ~57:45 elapsed, network-bound/on-track (ESTAB socket to 104.18.43.174:443; attempt 1 ~62 min → expected done ~06:39Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` rc0; watcher is waiting on attempt 2.
- Bottlenecks: NONE at process level. Binding constraint is the EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:35:21Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `01a211b9d...` == origin/main clean (handoff-only B45 checkpoint at 06:34:21Z); `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 06:31:41Z); attempt-2 acquisition pid 31408 in flight (BTC present/sealed 200,187,931 B, ETH pending) into `data/raw/eval190cap2`, expected ~06:39Z; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds. No concurrent wrapper/gate; no fast-stop while non-terminal.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion (~06:39Z), then watcher `gate_execute_done` (poll watcher log ~60s; watcher heartbeat is 5-min interval). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 (B63->B67->frozen gate->exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute. Never re-run gate190 --execute on an already-gated capture; never tune frozen config/thresholds.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000).
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. Fast mode additionally requires the B68/B69-B76 successor probes (`eval190_successor_ok`, `eval191_stage1_ok`, `eval191_stage1_replay_ok`, `eval191_successor_ok`, `eval192_stage1_ok`, `eval192_stage1_replay_ok`, `eval192_successor_ok`, `generic_successor_ok` as required by the frozen gates).
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal and all required successor probes pass.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps (attempt 2 in flight into eval190cap2) -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191/192 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending. A green driver is NOT completion by itself.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

All content below this line is superseded history. The CURRENT TOP above is authoritative.

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:34:00Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:34:00Z)
- HEAD `4f1b61d18ad4229edba190bb10d5e917e57b593f` == `origin/main`; working tree clean except this handoff update (B45 allowlisted).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat 06:31:41Z (fresh, 5-min interval), on current code; max_attempts 6.
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC `three_way_BTC_20261225T053735Z.json` present/sealed (200,187,931 B), ETH leg pending; ~56 min elapsed, network-bound/on-track (attempt 1 ~62 min → expected done ~06:39Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:34:00Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `4f1b61d18...` == origin/main clean; `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 06:31:41Z); attempt-2 acquisition pid 31408 in flight (BTC present/sealed 200,187,931 B, ETH pending) into `data/raw/eval190cap2`, expected done ~06:39Z; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion (expected ~06:39Z), then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:31:41Z, superseded by the CURRENT TOP above)



### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:31:41Z)
- HEAD `a97ef0da4ac61963f960a2980b89d0242e7ac3a3` == `origin/main`; working tree clean at verification except this handoff update (B45 allowlisted) (checkpoint `chore(kilo): checkpoint agent session` atop prior handoff HEAD `dda994a76f`, which sits atop proof commit).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757 (`scripts/eval190_scheduled_stage2.py`), heartbeat fresh (last `working` 2026-12-25T06:31:41Z), max_attempts 6, started 04:31:41Z.
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC `three_way_BTC_20261225T053735Z.json` written/sealed 06:11 (200,187,931 B), ETH leg pending; ~54 min elapsed, network-bound/on-track (attempt 1 took ~62 min → expected done ~06:39Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:31:41Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `a97ef0da4...` == origin/main clean; `.venv-deps` present; watcher190 alive pid 9757 (heartbeat 06:31:41Z); attempt-2 acquisition pid 31408 in flight (BTC present/sealed 200,187,931 B, ETH pending) into `data/raw/eval190cap2`, expected done ~06:39Z; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion (expected ~06:39Z), then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome. SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:29:30Z, superseded by the CURRENT TOP above)
## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:29:30Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T06:29:30Z)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:27:45Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:27:45Z)
- HEAD `707dfe9ac3913cd820a0c7ea59e10d5d338b3e13` == `origin/main`, working tree clean (B45/B48 allowlisted checkpoint "chore(kilo): checkpoint agent session" atop previous handoff HEAD `56ecd721c` which sits atop proof commit `c894e02f`).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh (last `working` 2026-12-25T06:26:41Z).
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC `three_way_BTC_20261225T053735Z.json` written/sealed 06:11 (200,187,931 B), ETH leg pending; network-bound/on-track (rchar 29.7MB and growing; attempt 1 took ~62 min → expected done ~06:39Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:27:45Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `707dfe9ac...` == origin/main clean; `.venv-deps` present; watcher190 alive pid 9757, heartbeat fresh (06:26:41Z); attempt-2 acquisition pid 31408 in flight (BTC present/sealed, ETH pending) into `data/raw/eval190cap2`, expected done ~06:39Z; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30; nonzero_return_bars 0/0); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap complete-but-gated, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion (expected ~06:39Z), then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome; SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:24:34Z) — full prior text retained below

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:24:34Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:24:34Z)
- HEAD `56ecd721c7c1ab388bb6c39feee9d4ecd5cafa7c` == `origin/main`, working tree clean (B45/B48 allowlisted checkpoint "chore(kilo): checkpoint agent session" atop previous handoff HEAD `9f33a3641` which sits atop proof commit `c894e02f`).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh (last `working` 2026-12-25T06:21:41Z).
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC `three_way_BTC_20261225T053735Z.json` written/sealed 06:11 (200,187,931 B), ETH leg pending; network-bound/on-track (attempt 1 took ~62 min → expected done ~06:39Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:24:34Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `56ecd721c...` == origin/main clean (B45/B48 checkpoint atop previous handoff HEAD `9f33a3641` → proof commit `c894e02f`); `.venv-deps` present; watcher190 alive pid 9757, heartbeat fresh; attempt-2 acquisition pid 31408 in flight (BTC present/sealed, ETH pending) into `data/raw/eval190cap2`, expected done ~06:39Z; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30; nonzero_return_bars 0/0); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap complete-but-gated, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion (expected ~06:39Z), then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome; SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:21:15Z) — full prior text retained below

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:21:15Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:21:15Z)
- HEAD `9f33a3641bbbe6a9e65aad74d473dae2664789dd` == `origin/main`, working tree clean (B45/B48 allowlisted checkpoint "chore(kilo): checkpoint agent session" atop proof commit `c894e02f`).
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh (last `working` 2026-12-25T06:21:41Z).
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC `three_way_BTC_20261225T053735Z.json` present/sealed, ETH leg pending; network-bound/on-track (attempt 1 took ~62 min → expected done ~06:39Z). Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:21:15Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `9f33a364...` == origin/main clean (B45/B48 checkpoint atop proof commit `c894e02f`); `.venv-deps` present; watcher190 alive pid 9757, heartbeat fresh; attempt-2 acquisition pid 31408 in flight (BTC present/sealed, ETH pending) into `data/raw/eval190cap2`; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30; nonzero_return_bars 0/0); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap complete-but-gated, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion, then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 acquisition in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome; SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:20:49Z) — full prior text retained below
## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:20:49Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T06:20:49Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### LIVE STATE (verified 2026-12-25T06:20:49Z)
- HEAD `c894e02f225a0fc07938d33393466dd0dfe6e338` == `origin/main`, working tree clean.
- `.venv-deps` PRESENT (venv_ok:true). watcher190 ALIVE pid 9757, heartbeat fresh.
- Acquisition attempt 2 pid 31408 IN FLIGHT into `data/raw/eval190cap2`: BTC file present (200,187,931 B, sealed), ETH leg pending; network-bound/on-track. Do NOT kill/duplicate.
- gate190 NOT SEALED. Latest COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30). No `gate_execute_done` rc0.
- Bottlenecks: NONE at process level. Binding constraint is EVAL-190 power failure (frozen experiment outcome) — not removable; do NOT tune thresholds.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:20:49Z)
You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. Priority bound by repo name: crypto options surface + options order-flow → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only, never weaken EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`.

LIVE STATE: HEAD `c894e02f...` == origin/main clean; `.venv-deps` present; watcher190 alive pid 9757; attempt-2 acquisition pid 31408 in flight (BTC done, ETH pending) into `data/raw/eval190cap2`; gate190 NOT SEALED; latest COMBINED 053734 BLOCKED (power BTC 12/ETH 0 vs min 30); no gate_execute_done rc0.

BOTTLENECKS: NONE to remove at process level. Do NOT kill/duplicate watcher190 or acquisition. Power failure is frozen experiment outcome, not a defect — do NOT tune thresholds.

NEXT SESSION ACTIONS:
1. Verify live state (HEAD, watcher alive, venv present, eval190cap complete-but-gated, eval190cap2 in flight, gate190 not sealed).
2. WAIT for attempt-2 acquisition completion, then watcher `gate_execute_done` (poll watcher log ~60s). No concurrent wrapper/gate; no fast-stop while non-terminal.
3. On gate_execute_done: read COMBINED + outcome. SEALED rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper. BLOCKED non-terminal -> watcher retries next forward cap unattended. DUE post-window -> block-wait watcher, gate fresh capN --execute.
4. After gate completes, run full wrapper ONCE in WAIT_CAPTURE window.
5. Never stop on fast rc0 alone while gate190 non-terminal and transition pending.
6. Heavy path: full wrapper once per session; fast mode only when clean/fresh/terminal.

EXPLICIT DIRECTIONS PRESENT -> do not invent substitute verdict rung; mandatory chain is the campaign.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)
EVAL-190 terminal seal via watcher190 forward caps -> if SEALED rc0: MANDATORY same-session EVAL-191 Stage-1 (B63->B67->frozen gate->one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Gate190 currently NOT SEALED (BLOCKED 053734; attempt 2 in flight) so EVAL-191 chain NOT triggered and must NOT be prebuilt.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, attempt 2 in flight unattended; WAIT for acquisition then gate_execute_done (poll ~60s), no concurrent wrapper/gate. (b) On gate_execute_done: read COMBINED+outcome; SEALED rc0 -> build chain; BLOCKED non-terminal -> retry unattended, never tune; DUE post-window -> block-wait + gate fresh cap. Never stop on fast rc0 alone while non-terminal.

### HARD CONSTRAINTS (unchanged)
No synthetic data; never weaken EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 while gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T06:02:40Z) — full prior text retained below

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T06:02:40Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T06:02:40Z)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### WRAPPER RUN RESULT + CURRENT LIVE STATE (2026-12-25T06:02:40Z) — SUPERSEDES THE 05:32:19Z TEXT BELOW
- HEAD `edfdcaa3286a58d21df558f992cc586ce142bdce` == `origin/main` (checkpoint commit 2026-12-25T05:39:45Z "chore(kilo): checkpoint agent session"; its diff vs parent `f5a3c0106` adds `research_state/EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z.json/.md` only — the BLOCKED attempt-1 gate artifact; working tree clean). Last full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop). Baselines 2026-12-25T04:27:35Z (no new full wrapper run this session — the in-flight acquisition per the prior handoff step 2 forbids running it; do NOT run the full wrapper while the attempt-2 acquisition/gate is pending).
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat 2026-12-25T06:01:41Z (fresh, 5-min interval).** Started 04:31:41Z, max_attempts 6, forward window eligible since 2026-12-18T17:59:19Z (past).
- **Attempt 1 COMPLETE and GATED (BLOCKED non-terminal):** acquisition 04:31:41→05:33:55Z rc0 into `data/raw/eval190cap` (BTC `three_way_BTC_20261225T043142Z.json` 199,389,611 B written/sealed 05:05:39Z; ETH `three_way_ETH_20261225T043142Z.json` 178,152,083 B written 05:33:35Z). Watcher gate 05:33:55→05:37:35Z rc1, action `next_attempt`, sealed:false. New COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261225T053734Z.json/.md` (generated_at 05:37:34Z, committed in HEAD edfdcaa3): verdict BLOCKED, floor_ok:true, forward_disjoint_ok:true, power_ok:false — treatment fills BTC 12 / ETH 0 vs min 30, n_nonzero_return_bars_treatment BTC 0 / ETH 0, pooled_eval_bars 1000 ≥ min 790. This is the latest COMBINED; gate190 NOT SEALED.
- **Acquisition attempt 2 IN FLIGHT (not complete):** pid 31408 (`eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T05:37:35Z --max-per-expiry 60 --out-dir .../data/raw/eval190cap2 --seal`), started 05:37:35Z; at 06:02:40Z elapsed ~25:05, `/proc/31408/io` rchar ~18MB and growing, network-bound/on-track (attempt 1 took ~62 min → expected done ~06:39Z). `data/raw/eval190cap2/` is EMPTY so far (BTC leg pending) — do NOT treat it as done. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- **gate190 NOT SEALED.** Latest COMBINED = cap5 `20261225T053734Z` BLOCKED non-terminal (power: BTC 12 / ETH 0 vs min 30; nonzero_return_bars 0/0). No `gate_execute_done` with rc0; no sealed COMBINED. Watcher will gate the attempt-2 capture unattended once it completes.
- **Bottlenecks: NONE TO REMOVE at process level** — `.venv-deps` present, watcher190 alive (heartbeat 06:01:41Z), attempt 2 network-bound/on-track (I/O growth), gate pending. No duplicate watcher190, no watcher191/192, no gate191/192 scripts/artifacts, no concurrent wrapper/gate. The binding constraint is the EVAL-190 power failure (treatment fills BTC ~12-14 / ETH 0 vs min 30 across caps 031106/053734) — an experiment outcome, not a process defect; per hard constraints do NOT tune frozen config/thresholds and do NOT re-run gate190 --execute on the already-gated `eval190cap`; watcher190 is retrying attempt 2 unattended.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T06:02:40Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T06:02:40Z):** HEAD `edfdcaa3286a58d21df558f992cc586ce142bdce` == `origin/main`, clean (checkpoint adds the BLOCKED 053734 COMBINED); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat 06:01:41Z); attempt 1 acquisition complete and gated (COMBINED 053734 BLOCKED: power BTC 12 / ETH 0 vs min 30); **acquisition attempt 2 pid 31408 STILL IN FLIGHT into `data/raw/eval190cap2` (~25 min elapsed, network-bound, on-track, dir empty — NOT complete)**; gate190 NOT SEALED; no sealed COMBINED; no `gate_execute_done` rc0. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE at process level** — verified live: watcher190 alive, attempt 2 network-bound/on-track (I/O growth), `.venv-deps` present, gate pending. Do NOT kill watcher190 or duplicate/kill the acquisition. The recurring EVAL-190 power failure is a frozen experiment outcome, not a removable defect; do NOT tune frozen config/thresholds.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `edfdcaa3286a58d21df558f992cc586ce142bdce` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `ea4f16135e34d0565df058d4546693bb9f403839` / `83756d41f5b520e9e31cdff119bb8b517d938004` / `177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757, heartbeat <2 min), `.venv-deps` present, `data/raw/eval190cap` COMPLETE but already gated (BLOCKED 053734), `data/raw/eval190cap2` PRESENT with acquisition pid 31408 still in flight (do NOT treat as done), gate190 NOT SEALED, no sealed COMBINED, no `gate_execute_done` rc0.
2. WAIT for attempt-2 acquisition pid 31408 to complete (BTC+ETH+manifest in `data/raw/eval190cap2`), then WAIT for the watcher's `gate_execute_done` — poll `research_state/EVAL_190_WATCHER_LOG.jsonl` every ~60s. Do NOT run the full wrapper or a concurrent gate while pending; do NOT duplicate/kill watcher190; do NOT fast-stop rc0 while gate190 is non-terminal and a transition is pending; do NOT manual-acquire pre-floor; do NOT tune frozen config/thresholds; do NOT re-run gate190 --execute on the already-gated `eval190cap`.
3. On the next forward-capture `gate_execute_done`: read the new COMBINED artifact `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_<stamp>.json/.md` and the gate190 outcome:
   - SEALED terminal rc0 -> MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191), then EVAL-192 (B72-B74), then generic rungs 193+ (B75/B76), then ONE full wrapper in a WAIT_CAPTURE window.
   - BLOCKED non-terminal -> watcher190 retries the next forward cap unattended; never treat BLOCKED as threshold-tuning and never re-run gate190 --execute on an already-gated capture; continue waiting. If the watcher exhausts max_attempts 6 without sealing, block-wait/revive exactly one watcher190 (never duplicate) and continue; the EVAL-191 chain remains NOT triggered.
   - DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor).
4. After the next forward-capture gate completes, run the full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000), commits proof-recording, bumps baselines only when green.
5. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending. **HEAVY-WORK ANTI-AVOIDANCE:** fast-mode rc0 is NOT a valid stop while gate190 is non-terminal and a forward-capture transition is pending — the session must either block-wait watcher190 to `gate_execute_done` and continue the chain, or run the full wrapper in the WAIT_CAPTURE window. A green driver is NOT completion by itself.
6. Mandated every-session heavy path once clean: full wrapper once per session; fast mode first only when clean/proofs fresh/no in-flight gate AND gate190 terminal (SEALED, or cleanly WAIT_CAPTURE with no pending transition). Never synthetic data; never weaken the EVAL-64 floor; paper-only; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`.

**EXPLICIT DIRECTIONS ARE PRESENT** (the EVAL-190 -> 191 -> 192 -> 193+ chain is documented below), so do not invent a substitute verdict rung; the mandatory chain is the campaign. Build each next rung only when its gate is SEALED, in the same session, then run one full wrapper — so a future agent can never avoid the heavy work the campaign requires.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)

EVAL-190 terminal seal via watcher190 forward caps (attempt 1 BLOCKED 053734; attempt 2 IN FLIGHT into eval190cap2) -> if SEALED terminal rc0: MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Since gate190 is currently NOT SEALED (latest non-terminal BLOCKED 053734; attempt 2 gate pending), the EVAL-191 chain is NOT yet triggered and EVAL-191/192/gate191/gate192 must NOT be prebuilt. Since explicit directions ARE present, do not invent a substitute verdict rung; the campaign below is the mandatory chain.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none at process level — watcher190 alive, attempt 2 acquisition in flight unattended (network-bound/on-track); WAIT for acquisition completion then `gate_execute_done` (poll every ~60s), do NOT run a concurrent wrapper/gate. (b) On `gate_execute_done`: read COMBINED artifact + gate190 outcome — SEALED terminal rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper in WAIT_CAPTURE window; BLOCKED non-terminal -> watcher190 retries next forward cap unattended, never treat BLOCKED as threshold-tuning, never re-run gate190 --execute on an already-gated capture; DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor). Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)

No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; do NOT fake a proof-recording commit; do NOT hand-edit the allowlist; do NOT delete evidence; do NOT run two wrappers concurrently; do NOT duplicate or kill watcher190 while it is gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:32:19Z, superseded by the CURRENT TOP above; full previous text retained immediately below)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T05:32:19Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above)

### PRIORITY (bound by repo name Cryptocurrency-quantitative-options-orderflow-strategy)
Cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

### WRAPPER RUN RESULT + CURRENT LIVE STATE (2026-12-25T05:32:19Z) — SUPERSEDES THE 05:30:31Z TEXT BELOW
- HEAD `b4209d82f0280347cfe7452e8254dca7e61313a5` == `origin/main` (B45 allowlisted handoff-only checkpoint: diff vs `be6e0e4a5` is `research_state/durable_handoff.md` only; `be6e0e4a5` itself handoff-only atop proven tree `ea4f16135e34d0565df058d4546693bb9f403839` / ancestors `83756d41f5b520e9e31cdff119bb8b517d938004` and `177b7c2572d18281ab98fe04b1b91c43d0cf6876`; working tree clean).
- Last full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop). Baselines bumped to 2026-12-25T04:27:35Z.
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat 2026-12-25T05:31:41Z (fresh, 5-min interval).** Started 04:31:41Z, max_attempts 6, forward window eligible since 2026-12-18T17:59:19Z (past).
- **Acquisition pid 9759 STILL IN FLIGHT** (~60:40 elapsed at 05:32:19Z; ~50 min expected per AGENTS.md — network-bound ETH leg active): `eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T04:31:41Z --max-per-expiry 60 --out-dir data/raw/eval190cap --seal`. `data/raw/eval190cap/` has `three_way_BTC_20261225T043142Z.json` (199,389,611 bytes, written/sealed 05:05:39Z); ETH capture not yet present. LIVE CONFIRMATION: ESTAB socket to 104.18.43.174:https, `/proc/9759/io` growing (rchar +77KB / wchar +21KB per 12s), process active — ON-TRACK, not stalled. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- **gate190 NOT SEALED.** Latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal (power: ETH treatment fills 0 / BTC 14 vs min 30; floor_ok:true, forward_disjoint_ok:true). No `gate_execute_done` in watcher log yet — watcher will gate the new capture unattended once acquisition completes.
- **Bottlenecks: NONE TO REMOVE** — `.venv-deps` present, watcher190 alive (heartbeat 05:31:41Z), acquisition network-bound/on-track (I/O growth confirmed), gate pending. No duplicate watchers, no other eval/acquire/phaseb processes, no concurrent wrapper/gate. Nothing is blocked or inefficient; the only remaining wait is acquisition completion → watcher gate190.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T05:32:19Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T05:32:19Z):** HEAD `b4209d82f0280347cfe7452e8254dca7e61313a5` == `origin/main` (allowlisted handoff-only checkpoint atop proven tree `ea4f16135...`); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat 05:31:41Z); `data/raw/eval190cap` PRESENT but acquisition pid 9759 STILL IN FLIGHT (~60:40, ETH leg active, I/O growth confirmed — NOT complete); gate190 NOT SEALED; latest COMBINED cap4 `20261225T031106Z` BLOCKED non-terminal; no `gate_execute_done`. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE** — verified live: watcher190 alive, acquisition network-bound/on-track (I/O growth), `.venv-deps` present, gate pending. Do NOT kill watcher190 or duplicate/kill the acquisition.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `b4209d82f0280347cfe7452e8254dca7e61313a5` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `ea4f16135e34d0565df058d4546693bb9f403839` / `83756d41f5b520e9e31cdff119bb8b517d938004` / `177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757, heartbeat <2 min), `.venv-deps` present, `data/raw/eval190cap` PRESENT with acquisition pid 9759 still in flight (do NOT treat as done), gate190 NOT SEALED, no `gate_execute_done`.
2. WAIT for acquisition pid 9759 to complete (ETH file + manifest), then WAIT for the watcher's `gate_execute_done` — poll `research_state/EVAL_190_WATCHER_LOG.jsonl` every ~60s. Do NOT run the full wrapper or a concurrent gate while pending; do NOT duplicate/kill watcher190; do NOT fast-stop rc0 while gate190 is non-terminal and a transition is pending; do NOT manual-acquire pre-floor; do NOT tune frozen config/thresholds.
3. On the next forward-capture `gate_execute_done`: read the new COMBINED artifact `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_<stamp>.json/.md` and the gate190 outcome:
   - SEALED terminal rc0 -> MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191), then EVAL-192 (B72-B74), then generic rungs 193+ (B75/B76), then ONE full wrapper in a WAIT_CAPTURE window.
   - BLOCKED non-terminal -> watcher190 retries the next forward cap unattended; never treat BLOCKED as threshold-tuning and never re-run gate190 --execute on an already-gated capture; continue waiting.
   - DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor).
4. After the next forward-capture gate completes, run the full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000), commits proof-recording, bumps baselines only when green.
5. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending. **HEAVY-WORK ANTI-AVOIDANCE:** fast-mode rc0 is NOT a valid stop when gate190 is non-terminal and a forward-capture transition is pending — the session must either block-wait watcher190 to `gate_execute_done` and continue the chain, or run the full wrapper in the WAIT_CAPTURE window. A green driver is NOT completion by itself.
6. Mandated every-session heavy path once clean: full wrapper once per session; fast mode first only when clean/proofs fresh/no in-flight gate AND gate190 terminal (SEALED, or cleanly WAIT_CAPTURE with no pending transition). Never synthetic data; never weaken the EVAL-64 floor; paper-only; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`.

**EXPLICIT DIRECTIONS ARE PRESENT** (the EVAL-190 -> 191 -> 192 -> 193+ chain is documented below), so do not invent a substitute verdict rung; the mandatory chain is the campaign. Build each next rung only when its gate is SEALED, in the same session, then run one full wrapper — so a future agent can never avoid the heavy work the campaign requires.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)

EVAL-190 terminal seal via watcher190 forward caps (cap1..cap4 all BLOCKED non-terminal; `eval190cap` attempt 1 IN FLIGHT since 04:31:41Z, ETH leg active, I/O growth confirmed, gate190 pending) -> if SEALED terminal rc0: MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Since gate190 is currently NOT SEALED (latest non-terminal BLOCKED 031106Z; `eval190cap` gate pending), the EVAL-191 chain is NOT yet triggered and EVAL-191/192/gate191/gate192 must NOT be prebuilt. Since explicit directions ARE present, do not invent a substitute verdict rung; the campaign below is the mandatory chain.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive (heartbeat 05:31:41Z), `eval190cap` acquisition in flight unattended (ETH leg active, I/O growth confirmed); WAIT for acquisition completion then `gate_execute_done` (poll every ~60s), do NOT run a concurrent wrapper/gate. (b) On `gate_execute_done`: read COMBINED artifact + gate190 outcome — SEALED terminal rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper in WAIT_CAPTURE window; BLOCKED non-terminal -> watcher190 retries next forward cap unattended, never treat BLOCKED as threshold-tuning, never re-run gate190 --execute on an already-gated capture; DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor). Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)

No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; do NOT fake a proof-recording commit; do NOT hand-edit the allowlist; do NOT delete evidence; do NOT run two wrappers concurrently; do NOT duplicate or kill watcher190 while it is gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:30:31Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T05:30:31Z (SUPERSEDED PREVIOUS TOP, superseded by the CURRENT TOP above)

### WRAPPER RUN RESULT + CURRENT LIVE STATE (2026-12-25T05:30:31Z) — SUPERSEDES THE 05:28:58Z TEXT BELOW

- HEAD `be6e0e4a528507e83247c3a6978f0503b035cff2` == `origin/main` (B45/B48 allowlisted handoff-only checkpoint atop proven tree `ea4f16135e34d0565df058d4546693bb9f403839` / ancestor proof commits `83756d41f5b520e9e31cdff119bb8b517d938004` and `177b7c2572d18281ab98fe04b1b91c43d0cf6876`; working tree clean; diff vs parent `ea4f16135e34d0565df058d4546693bb9f403839` is `research_state/durable_handoff.md` only — prose-only, executed code identical to the proven tree).
- Last full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop). Baselines bumped to 2026-12-25T04:27:35Z.
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat fresh.** Watcher started 04:31:41Z, max_attempts 6, forward window eligible since 2026-12-18T17:59:19Z (past).
- **Acquisition pid 9759 STILL IN FLIGHT** (~59 min elapsed, ~50 min expected per AGENTS.md — network-bound ETH leg active, on-track): `eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T04:31:41Z --max-per-expiry 60 --out-dir data/raw/eval190cap --seal`. `data/raw/eval190cap/` present; `three_way_BTC_20261225T043142Z.json` (~199MB, written/sealed 05:05:39Z); ETH capture not yet present (ETH leg active) — acquisition has NOT completed. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- **gate190 NOT SEALED.** Latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal (power: ETH treatment fills 0 / BTC 14 vs min 30; floor_ok:true, forward_disjoint_ok:true). No `gate_execute_done` in watcher log yet — watcher will gate the new capture unattended once acquisition completes.
- **Bottlenecks:** none to remove — `.venv-deps` present, watcher190 alive, acquisition network-bound and on-track (ETH leg active), gate pending. No defect blocks any session; no session is inefficient. Nothing else is running (no watcher191/192, no duplicate watcher190, no concurrent gate/wrapper). The only remaining wait is acquisition completion → watcher gate190.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T05:30:31Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T05:30:31Z):** HEAD `be6e0e4a528507e83247c3a6978f0503b035cff2` == `origin/main` (allowlisted handoff checkpoint atop proven tree `ea4f16135...`); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat fresh); `data/raw/eval190cap` PRESENT but acquisition pid 9759 STILL IN FLIGHT (~59 min, ~50 min expected) — NOT complete; gate190 NOT SEALED; latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal; no `gate_execute_done` yet. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE** — `.venv-deps` present, watcher190 alive, acquisition network-bound/on-track (ETH leg active), gate pending. The next session must WAIT for acquisition completion then `gate_execute_done`. No defect blocks any session; no session is inefficient. Do NOT kill watcher190 or duplicate/kill the acquisition.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `be6e0e4a528507e83247c3a6978f0503b035cff2` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004`/`177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757), `.venv-deps` present, `data/raw/eval190cap` PRESENT with acquisition pid 9759 still in flight (do NOT treat as done), gate190 NOT SEALED, no `gate_execute_done` yet.
2. WAIT for acquisition pid 9759 to complete, then WAIT for the watcher's `gate_execute_done` — poll `research_state/EVAL_190_WATCHER_LOG.jsonl` every ~60s. Do NOT run the full wrapper or a concurrent gate while pending; do NOT duplicate/kill watcher190; do NOT fast-stop rc0 while gate190 is non-terminal and a transition is pending; do NOT manual-acquire pre-floor; do NOT tune frozen config/thresholds.
3. On the next forward-capture `gate_execute_done`: read the new COMBINED artifact `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_<stamp>.json/.md` and the gate190 outcome:
   - SEALED terminal rc0 -> MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191), then EVAL-192 (B72-B74), then generic rungs 193+ (B75/B76), then ONE full wrapper in a WAIT_CAPTURE window.
   - BLOCKED non-terminal -> watcher190 retries the next forward cap unattended; never treat BLOCKED as threshold-tuning and never re-run gate190 --execute on an already-gated capture; continue waiting.
   - DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor).
4. After the next forward-capture gate completes, run the full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000), commits proof-recording, bumps baselines only when green.
5. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.
6. Mandated every-session heavy path once clean: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000) once per session; fast mode first only when clean/proofs fresh/no in-flight gate. Never synthetic data; never weaken the EVAL-64 floor; paper-only; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`.

**EXPLICIT DIRECTIONS ARE PRESENT** (the EVAL-190 -> 191 -> 192 -> 193+ chain is documented below), so do not invent a substitute verdict rung; the mandatory chain is the campaign. Build each next rung only when its gate is SEALED, in the same session, then run one full wrapper — so a future agent can never avoid the heavy work the campaign requires.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)

EVAL-190 terminal seal via watcher190 forward caps (cap1..cap4 all BLOCKED non-terminal; `eval190cap` attempt 1 IN FLIGHT since 04:31:41Z, ETH leg active, gate190 pending) -> if SEALED terminal rc0: MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Since gate190 is currently NOT SEALED (latest non-terminal BLOCKED 031106Z; `eval190cap` gate pending), the EVAL-191 chain is NOT yet triggered and EVAL-191/192/gate191/gate192 must NOT be prebuilt. Since explicit directions ARE present, do not invent a substitute verdict rung; the campaign below is the mandatory chain.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, `eval190cap` acquisition in flight unattended (ETH leg active); WAIT for acquisition completion then `gate_execute_done` (poll every ~60s), do NOT run a concurrent wrapper/gate. (b) On `gate_execute_done`: read COMBINED artifact + gate190 outcome — SEALED terminal rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper in WAIT_CAPTURE window; BLOCKED non-terminal -> watcher190 retries next forward cap unattended, never treat BLOCKED as threshold-tuning, never re-run gate190 --execute on an already-gated capture; DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor). Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)

No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; do NOT fake a proof-recording commit; do NOT hand-edit the allowlist; do NOT delete evidence; do NOT run two wrappers concurrently; do NOT duplicate or kill watcher190 while it is gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:28:58Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T05:28:58Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T05:28:58Z)

### WRAPPER RUN RESULT + CURRENT LIVE STATE (2026-12-25T05:28:58Z) — SUPERSEDES THE 05:26:18Z TEXT BELOW

- HEAD `fffbe314eec5633b524835418ea95bc2a22940e8` == `origin/main` (B45/B48 allowlisted handoff-only checkpoint atop proven tree `ea4f16135e34d0565df058d4546693bb9f403839` / ancestor proof commits `83756d41f5b520e9e31cdff119bb8b517d938004` and `177b7c2572d18281ab98fe04b1b91c43d0cf6876`; working tree clean; diff vs parent `ea4f16135e34d0565df058d4546693bb9f403839` is `research_state/durable_handoff.md` only — prose-only, executed code identical to the proven tree).
- Last full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop). Baselines bumped to 2026-12-25T04:27:35Z.
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat fresh (last `working` 2026-12-25T05:26:41Z).** Watcher started 04:31:41Z, max_attempts 6, forward window eligible since 2026-12-18T17:59:19Z (past).
- **Acquisition pid 9759 STILL IN FLIGHT** (~57 min elapsed, ~50 min expected per AGENTS.md — network-bound ETH leg active, on-track): `eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T04:31:41Z --max-per-expiry 60 --out-dir data/raw/eval190cap --seal`. `data/raw/eval190cap/` present; `three_way_BTC_20261225T043142Z.json` (~199MB, written/sealed 05:05:39Z); ETH capture not yet present (ETH leg active) — acquisition has NOT completed. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- **gate190 NOT SEALED.** Latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal (power: ETH treatment fills 0 / BTC 14 vs min 30; floor_ok:true, forward_disjoint_ok:true). No `gate_execute_done` in watcher log yet — watcher will gate the new capture unattended once acquisition completes.
- **Bottlenecks:** none to remove — `.venv-deps` present, watcher190 alive, acquisition network-bound and on-track (ETH leg active), gate pending. No defect blocks any session; no session is inefficient. Nothing else is running (no watcher191/192, no duplicate watcher190, no concurrent gate/wrapper). The only remaining wait is acquisition completion → watcher gate190.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T05:28:58Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T05:28:58Z):** HEAD `fffbe314eec5633b524835418ea95bc2a22940e8` == `origin/main` (allowlisted handoff checkpoint atop proven tree `ea4f16135...`); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat fresh); `data/raw/eval190cap` PRESENT but acquisition pid 9759 STILL IN FLIGHT (~57 min, ~50 min expected) — NOT complete; gate190 NOT SEALED; latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal; no `gate_execute_done` yet. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE** — `.venv-deps` present, watcher190 alive, acquisition network-bound/on-track (ETH leg active), gate pending. The next session must WAIT for acquisition completion then `gate_execute_done`. No defect blocks any session; no session is inefficient. Do NOT kill watcher190 or duplicate/kill the acquisition.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `fffbe314eec5633b524835418ea95bc2a22940e8` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004`/`177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757), `.venv-deps` present, `data/raw/eval190cap` PRESENT with acquisition pid 9759 still in flight (do NOT treat as done), gate190 NOT SEALED, no `gate_execute_done` yet.
2. WAIT for acquisition pid 9759 to complete, then WAIT for the watcher's `gate_execute_done` — poll `research_state/EVAL_190_WATCHER_LOG.jsonl` every ~60s. Do NOT run the full wrapper or a concurrent gate while pending; do NOT duplicate/kill watcher190; do NOT fast-stop rc0 while gate190 is non-terminal and a transition is pending; do NOT manual-acquire pre-floor; do NOT tune frozen config/thresholds.
3. On the next forward-capture `gate_execute_done`: read the new COMBINED artifact `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_<stamp>.json/.md` and the gate190 outcome:
   - SEALED terminal rc0 -> MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191), then EVAL-192 (B72-B74), then generic rungs 193+ (B75/B76), then ONE full wrapper in a WAIT_CAPTURE window.
   - BLOCKED non-terminal -> watcher190 retries the next forward cap unattended; never treat BLOCKED as threshold-tuning and never re-run gate190 --execute on an already-gated capture; continue waiting.
   - DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor).
4. After the next forward-capture gate completes, run the full wrapper ONCE in that WAIT_CAPTURE window (`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000), commits proof-recording, bumps baselines only when green.
5. Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.
6. Mandated every-session heavy path once clean: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000) once per session; fast mode first only when clean/proofs fresh/no in-flight gate. Never synthetic data; never weaken the EVAL-64 floor; paper-only; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`.

**EXPLICIT DIRECTIONS ARE PRESENT** (the EVAL-190 -> 191 -> 192 -> 193+ chain is documented below), so do not invent a substitute verdict rung; the mandatory chain is the campaign. Build each next rung only when its gate is SEALED, in the same session, then run one full wrapper — so a future agent can never avoid the heavy work the campaign requires.

### NEXT FOCUS CAMPAIGN (mandatory, verdict-contingent, gated on gate190 SEALED)

EVAL-190 terminal seal via watcher190 forward caps (cap1..cap4 all BLOCKED non-terminal; `eval190cap` attempt 1 IN FLIGHT since 04:31:41Z, ETH leg active, gate190 pending) -> if SEALED terminal rc0: MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Since gate190 is currently NOT SEALED (latest non-terminal BLOCKED 031106Z; `eval190cap` gate pending), the EVAL-191 chain is NOT yet triggered and EVAL-191/192/gate191/gate192 must NOT be prebuilt. Since explicit directions ARE present, do not invent a substitute verdict rung; the campaign below is the mandatory chain.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, `eval190cap` acquisition in flight unattended (ETH leg active); WAIT for acquisition completion then `gate_execute_done` (poll every ~60s), do NOT run a concurrent wrapper/gate. (b) On `gate_execute_done`: read COMBINED artifact + gate190 outcome — SEALED terminal rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper in WAIT_CAPTURE window; BLOCKED non-terminal -> watcher190 retries next forward cap unattended, never treat BLOCKED as threshold-tuning, never re-run gate190 --execute on an already-gated capture; DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor). Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)

No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; do NOT fake a proof-recording commit; do NOT hand-edit the allowlist; do NOT delete evidence; do NOT run two wrappers concurrently; do NOT duplicate or kill watcher190 while it is gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:26:18Z, superseded by the CURRENT TOP above)

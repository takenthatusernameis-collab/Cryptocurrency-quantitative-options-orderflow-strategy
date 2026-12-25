## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T05:19:29Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T05:19:29Z)

### WRAPPER RUN RESULT + CURRENT LIVE STATE (2026-12-25T05:19:29Z) — SUPERSEDES THE 05:16:00Z TEXT BELOW

- HEAD `9b4c416364a37229d6262598e02ca62fca570156` == `origin/main` (B45 allowlisted handoff checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004` / ancestor proof commit `177b7c2572d18281ab98fe04b1b91c43d0cf6876`; working tree clean at verify time; diff vs parent `5d42456b99cea4f85a5bfdba258719f9503186aa` is `research_state/durable_handoff.md` only).
- Last full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop). Baselines bumped to 2026-12-25T04:27:35Z.
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat fresh (last `working` 2026-12-25T05:16:41Z, ~3 min old).** Watcher started 04:31:41Z, max_attempts 6, forward window eligible since 2026-12-18T17:59:19Z (past).
- **Acquisition pid 9759 STILL IN FLIGHT** (~48 min elapsed, ~50 min expected per AGENTS.md): `eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T04:31:41Z --max-per-expiry 60 --out-dir data/raw/eval190cap --seal`. `data/raw/eval190cap/` present; `three_way_BTC_20261225T043142Z.json` (~199MB, written/sealed 05:05:39Z); ETH capture not yet present (ETH leg active, network-bound on-track) — acquisition has NOT completed. Do NOT kill watcher190 or spawn/duplicate the acquisition.
- **gate190 NOT SEALED.** Latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal (power: ETH treatment fills 0 / BTC 14 vs min 30; floor_ok:true, forward_disjoint_ok:true). No `gate_execute_done` in watcher log yet — watcher will gate the new capture unattended once acquisition completes.
- **Bottlenecks:** none to remove — `.venv-deps` present, watcher190 alive, acquisition network-bound and on-track (ETH leg active), gate pending. No defect blocks any session; no session is inefficient. Nothing else is running (no watcher191/192, no duplicate watcher190, no concurrent gate/wrapper). The only remaining wait is acquisition completion → watcher gate190.
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:16:00Z, superseded by the CURRENT TOP above)

- HEAD `5d42456b99cea4f85a5bfdba258719f9503186aa` == `origin/main` (B45 allowlisted handoff checkpoint atop proof commit `83756d41f...`); watcher190 ALIVE pid 9757 (heartbeat 05:11:41Z); acquisition pid 9759 IN FLIGHT (~44 min); gate190 NOT SEALED (latest BLOCKED cap4 `20261225T031106Z`); no `gate_execute_done`; baselines 2026-12-25T04:27:35Z. Superseded only by the new HEAD/acquisition timing above.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T05:19:29Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T05:19:29Z):** HEAD `9b4c416364a37229d6262598e02ca62fca570156` == `origin/main` (allowlisted handoff checkpoint atop proof commit `83756d41f...`); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat fresh 05:16:41Z); `data/raw/eval190cap` PRESENT but acquisition pid 9759 STILL IN FLIGHT (~48 min, ~50 min expected; ETH leg active) — NOT complete; gate190 NOT SEALED; latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal; no `gate_execute_done` yet. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE** — `.venv-deps` present, watcher190 alive, acquisition network-bound/on-track (ETH leg active), gate pending. The next session must WAIT for acquisition completion then `gate_execute_done`. No defect blocks any session; no session is inefficient.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `9b4c416364a37229d6262598e02ca62fca570156` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004`/`177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757), `.venv-deps` present, `data/raw/eval190cap` PRESENT with acquisition pid 9759 still in flight (do NOT treat as done), gate190 NOT SEALED, no `gate_execute_done` yet.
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

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:14:15Z, superseded by the CURRENT TOP above)

- HEAD was `b2657fadcf5015195ea734967efe4d5ac480d822` == `origin/main` (B45 allowlisted handoff checkpoint atop proof commit `83756d41f...`); watcher190 ALIVE pid 9757 (heartbeat 05:11:41Z); acquisition pid 9759 IN FLIGHT (~43 min); gate190 NOT SEALED (latest BLOCKED cap4 `20261225T031106Z`); no `gate_execute_done`; baselines 2026-12-25T04:27:35Z. Superseded only by the new HEAD/acquisition timing above.

### INFERRED INITIAL TASK MESSAGE (2026-12-25T05:14:15Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T05:14:15Z):** HEAD `b2657fadcf5015195ea734967efe4d5ac480d822` == `origin/main` (allowlisted handoff checkpoint atop proof commit `83756d41f...`); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat fresh); `data/raw/eval190cap` PRESENT but acquisition pid 9759 STILL IN FLIGHT (~43 min, ~50 min expected) — NOT complete; gate190 NOT SEALED; latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal; no `gate_execute_done` yet. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE** — `.venv-deps` present, watcher190 alive, acquisition network-bound/on-track (ETH leg active), gate pending. The next session must WAIT for acquisition completion then `gate_execute_done`. No defect blocks any session; no session is inefficient.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `b2657fadcf5015195ea734967efe4d5ac480d822` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004`/`177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757), `.venv-deps` present, `data/raw/eval190cap` PRESENT with acquisition pid 9759 still in flight (do NOT treat as done), gate190 NOT SEALED, no `gate_execute_done` yet.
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

EVAL-190 terminal seal via watcher190 forward caps (cap1..cap4 all BLOCKED non-terminal; `eval190cap` attempt 1 IN FLIGHT since 04:31:41Z, gate190 pending) -> if SEALED terminal rc0: MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Since gate190 is currently NOT SEALED (latest non-terminal BLOCKED 031106Z; `eval190cap` gate pending), the EVAL-191 chain is NOT yet triggered and EVAL-191/192/gate191/gate192 must NOT be prebuilt. Since explicit directions ARE present, do not invent a substitute verdict rung; the campaign below is the mandatory chain.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, `eval190cap` acquisition in flight unattended; WAIT for acquisition completion then `gate_execute_done` (poll every ~60s), do NOT run a concurrent wrapper/gate. (b) On `gate_execute_done`: read COMBINED artifact + gate190 outcome — SEALED terminal rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper in WAIT_CAPTURE window; BLOCKED non-terminal -> watcher190 retries next forward cap unattended, never treat BLOCKED as threshold-tuning, never re-run gate190 --execute on an already-gated capture; DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor). Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)

No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; do NOT fake a proof-recording commit; do NOT hand-edit the allowlist; do NOT delete evidence; do NOT run two wrappers concurrently; do NOT duplicate or kill watcher190 while it is gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:09:13Z, superseded by the CURRENT TOP above)

## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-25T05:09:13Z (CURRENT TOP, LIVE-VERIFIED 2026-12-25T05:09:13Z)

### WRAPPER RUN RESULT + CURRENT LIVE STATE (2026-12-25T05:09:13Z) — SUPERSEDES THE 05:07:02Z TEXT BELOW

- HEAD `d2fc6776f6c21bbcb8590db1a78b7d5ade2f6819` == `origin/main` ("chore(kilo): checkpoint agent session"; B45 allowlisted handoff checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004` / ancestor proof commit `177b7c2572d18281ab98fe04b1b91c43d0cf6876`; working tree clean).
- Last full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop). Baselines bumped to 2026-12-25T04:27:35Z.
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat fresh (last `working` 2026-12-25T05:06:41Z).** Watcher started 04:31:41Z, max_attempts 6, forward window eligible since 2026-12-18T17:59:19Z (past).
- **Acquisition pid 9759 STILL IN FLIGHT** (~38 min elapsed, ~50 min expected per AGENTS.md): `eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-25T04:31:41Z --max-per-expiry 60 --out-dir data/raw/eval190cap --seal`. `data/raw/eval190cap/` present; `three_way_BTC_20261225T043142Z.json` (~199MB) written; ETH capture not yet present — acquisition has NOT completed (the 05:07:02Z handoff's "COMPLETED ~05:05Z" claim was premature). Do NOT kill watcher190 or spawn a duplicate acquisition.
- **gate190 NOT SEALED.** Latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal (power: ETH treatment fills 0 / BTC 14 vs min 30; floor_ok:true, forward_disjoint_ok:true). No `gate_execute_done` in watcher log yet — watcher processing the new capture through gate190 unattended once acquisition completes.
- **Bottlenecks:** none to remove — `.venv-deps` rebuilt, watcher190 alive, acquisition running unattended, gate pending. The prior handoff's claim that acquisition completed was incorrect; the next session must WAIT for acquisition completion then `gate_execute_done`. No defect blocks any session; no session is inefficient. Nothing else is running (no watcher191/192, no duplicate watcher190, no concurrent gate/wrapper).
- No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).

### INFERRED INITIAL TASK MESSAGE (2026-12-25T05:09:13Z)

You are resuming `Cryptocurrency-quantitative-options-orderflow-strategy`. The repo name binds the priority: **cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data**, with strict forward/disjoint evidence, paper-only, never weakening the EVAL-64 floor, and never re-running/re-litigating/re-sealing sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture).

**LIVE STATE (verified 2026-12-25T05:09:13Z):** HEAD `d2fc6776f6c21bbcb8590db1a78b7d5ade2f6819` == `origin/main` (allowlisted handoff checkpoint atop proof commit `83756d41f...`); `.venv-deps` PRESENT; watcher190 ALIVE (pid 9757, heartbeat fresh); `data/raw/eval190cap` PRESENT but acquisition pid 9759 STILL IN FLIGHT (~38 min, ~50 min expected) — NOT complete; gate190 NOT SEALED; latest EVAL-190 COMBINED = cap4 `20261225T031106Z` BLOCKED non-terminal; no `gate_execute_done` yet. Baselines 2026-12-25T04:27:35Z.

**BOTTLENECKS: NONE TO REMOVE** — `.venv-deps` rebuilt, watcher190 alive, acquisition running unattended, gate pending. The prior handoff wrongly claimed acquisition completed; the next session must WAIT for acquisition completion then `gate_execute_done`. No defect blocks any session; no session is inefficient.

**NEXT SESSION ACTIONS (in order; future agents must never avoid the heavy working):**
1. Verify live state first: `git log -1 --format=%H` (must be `d2fc6776f6c21bbcb8590db1a78b7d5ade2f6819` == `origin/main`, or a B45/B48 allowlisted checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004`/`177b7c2572d18281ab98fe04b1b91c43d0cf6876`); confirm watcher190 alive (pid 9757), `.venv-deps` present, `data/raw/eval190cap` PRESENT with acquisition pid 9759 still in flight (do NOT treat as done), gate190 NOT SEALED, no `gate_execute_done` yet.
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

EVAL-190 terminal seal via watcher190 forward caps (cap1..cap4 all BLOCKED non-terminal; `eval190cap` attempt 1 IN FLIGHT since 04:31:41Z, gate190 pending) -> if SEALED terminal rc0: MANDATORY same-session build of EVAL-191 Stage-1 (B63 preregistration -> B67 replay -> frozen gate -> exactly one watcher191) -> EVAL-192 (B72-B74) -> generic rungs 193+ (B75/B76) -> ONE full wrapper per WAIT_CAPTURE window. Since gate190 is currently NOT SEALED (latest non-terminal BLOCKED 031106Z; `eval190cap` gate pending), the EVAL-191 chain is NOT yet triggered and EVAL-191/192/gate191/gate192 must NOT be prebuilt. Since explicit directions ARE present, do not invent a substitute verdict rung; the campaign below is the mandatory chain.

MANDATORY HEAVY WORK CHECKLIST: (a) Bottlenecks none — watcher190 alive, `eval190cap` acquisition in flight unattended; WAIT for acquisition completion then `gate_execute_done` (poll every ~60s), do NOT run a concurrent wrapper/gate. (b) On `gate_execute_done`: read COMBINED artifact + gate190 outcome — SEALED terminal rc0 -> MANDATORY same-session build EVAL-191 Stage-1 -> EVAL-192 -> generic rungs 193+ -> ONE full wrapper in WAIT_CAPTURE window; BLOCKED non-terminal -> watcher190 retries next forward cap unattended, never treat BLOCKED as threshold-tuning, never re-run gate190 --execute on an already-gated capture; DUE post-window -> block-wait watcher190 in-session, then gate a fresh `eval190capN` with `--execute` (never manual-acquire pre-floor). Never stop on fast rc0 alone while gate190 is non-terminal and a transition is pending.

### HARD CONSTRAINTS (unchanged)

No synthetic data; never weaken the EVAL-64 floor; paper-only; never re-run/re-litigate/re-seal sealed EVAL-02..189 or `src/` (EVAL-190 is NOT sealed; do not re-run an already-gated capture); never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap `.venv-deps`; do NOT fake a proof-recording commit; do NOT hand-edit the allowlist; do NOT delete evidence; do NOT run two wrappers concurrently; do NOT duplicate or kill watcher190 while it is gating.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:07:02Z, superseded by the CURRENT TOP above)

- HEAD `95b3594de526cc0475081dd97707bd781b885e7e` == `origin/main` (B45 handoff-only checkpoint atop proof commit `83756d41f5b520e9e31cdff119bb8b517d938004` / ancestor proof commit `177b7c2572d18281ab98fe04b1b91c43d0cf6876`; working tree clean; diff vs `0ee5cfe42` is `research_state/durable_handoff.md` only).
- Full canonical wrapper run 2026-12-25T04:31:44Z: overall_ok:true rc0. `.venv-deps` PRESENT (venv_ok:true); driver rc0 2484 tests/27 diagnostics (generated_at 04:27:35Z); audit rc0 PASS; pytest 199 passed; gates 184/185/186 SEALED rc0; step4/5 BLOCKED_NO_CAPTURE accepted (`data/raw/eval185cap` absent — data-presence, not a verdict change); gate189 SEALED rc0; gate190 WAIT_CAPTURE rc10 (ok-to-stop).
- Baselines `DEFAULT_DRIVER_NOT_BEFORE` / `DEFAULT_AUDIT_NOT_BEFORE` = 2026-12-25T04:27:35Z.
- **watcher190 ALIVE: pid 9757 (`scripts/eval190_scheduled_stage2.py`), on current code, heartbeat fresh (last `working` 2026-12-25T05:06:41Z).** Child acquisition pid 9759 COMPLETED ~05:05Z; `data/raw/eval190cap` NOW PRESENT (`three_way_BTC_20261225T043142Z.json`, sealed). No `gate_execute_done` yet (0 in watcher log) — watcher is processing the new capture through gate190 unattended.
- **Latest EVAL-190 gate remains cap4 `20261225T031106Z` BLOCKED non-terminal (power: ETH treatment fills 0 / BTC 14 vs min 30). gate190 NOT SEALED.** No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild; contingent on gate190 SEALED).
- **Bottlenecks REMOVED:** `.venv-deps` rebuilt; watcher190 alive; forward capture present and being gated unattended. No defect remains; no duplicate/kill needed. Nothing else is running (no watcher191/192, no duplicate watcher190, no concurrent gate/wrapper). The only remaining wait is the network-bound gate190 execution on `eval190cap`.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:04:30Z, superseded by the 05:07:02Z text above)

- HEAD `0ee5cfe4283b3186abbe153e37cac60c2175974f` == `origin/main` at 05:04:30Z (B45 handoff-only checkpoint atop proof commit `83756d41f...` / ancestor `177b7c257...`; working tree clean); advanced to `95b3594de` (this handoff refresh) at 05:07:02Z.
- watcher190 ALIVE pid 9757, heartbeat fresh last `working` 05:06:41Z; acquisition COMPLETED ~05:05Z; `data/raw/eval190cap` PRESENT; no `gate_execute_done` yet. gate190 NOT SEALED; latest non-terminal BLOCKED cap4 `20261225T031106Z`. Baselines bumped to 2026-12-25T04:27:35Z.

### SUPERSEDED PREVIOUS TOP (2026-12-25T05:00:05Z, superseded by the 05:04:30Z text above)

- HEAD was `1cc3d82934a3a9536d87d809084cb232ca0fe751` == `origin/main` at 05:00:05Z (B45 handoff-only checkpoint atop proof commit `83756d41f...` / ancestor proof commit `177b7c257...`); advanced to `0ee5cfe42` (this handoff refresh) at 05:04:30Z; working tree clean.
- watcher190 ALIVE pid 9757, heartbeat fresh last `working` 05:01:41Z; acquisition pid 9759 IN FLIGHT since 04:31:41Z, expected completion ~05:21–05:35Z. gate190 NOT SEALED; latest non-terminal BLOCKED cap4 `20261225T031106Z`. Baselines bumped to 2026-12-25T04:27:35Z.

### SUPERSEDED PREVIOUS TOP (2026-12-25T04:55:40Z, superseded by the CURRENT TOP above)

- HEAD was `60755375843b46e56e1b8d57187541e65b4a177a` == `origin/main` at 04:55:40Z (B45 handoff-only checkpoint atop proof commit `83756d41f...`); advanced to `1cc3d8293` (the 05:00:05Z handoff refresh) at 05:00:05Z; working tree clean.
- watcher190 ALIVE pid 9757, heartbeat fresh last `working` 04:56:41Z; acquisition pid 9759 IN FLIGHT since 04:31:41Z, expected completion ~05:21–05:35Z. gate190 NOT SEALED; latest non-terminal BLOCKED cap4 `20261225T031106Z`. Baselines bumped to 2026-12-25T04:27:35Z.

### SUPERSEDED PREVIOUS TOP (2026-12-25T04:55:15Z, superseded by the CURRENT TOP above)

- HEAD was `200363034d3f5f60995d0561751578d1275bf795` == `origin/main` at 04:17:18Z, advanced to `0d0a1f49` (allowlisted handoff checkpoint, 04:51:05Z) with proof commit `177b7c2572d18281ab98fe04b1b91c43d0cf6876` ancestor; working tree clean.
- watcher190 ALIVE with heartbeat fresh last `working` 04:46:41Z (now 04:51:41Z); acquisition pid 9759 IN FLIGHT since 04:31:41Z. gate190 NOT SEALED; latest non-terminal BLOCKED cap4 `20261225T031106Z`. Baselines bumped to 2026-12-25T04:27:35Z.
- Sealed state: gate189 SEALED rc0 (terminal); EVAL-186 NO-GO CONFIRMED (PASS) 20261126T021741Z; EVAL-188 NO-GO CONFIRMED (PASS) 20261210T120158Z; EVAL-189 NO-GO CONFIRMED (PASS) 20261214T175742Z; EVAL-190 Stage-1 replay `EVAL_190_STAGE1_REPLAY_20261214T184421Z` ok:true (B67 satisfied); EVAL-190 Stage-1 preregistration `EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z` (B63 satisfied); EVAL-190_SEALED_COST_AUDIT PASS standing; no EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild).

### HISTORICAL STATE (2026-12-25T04:19:19Z, superseded)

HEAD was `f537e3b627830f5ec5fd1d32862c9339d2c39fb5` == `origin/main` at 04:17:18Z; watcher190 was DEAD with `.venv-deps` ABSENT; both bottlenecks removed by the 04:31:44Z full wrapper run. cap1..cap4 all BLOCKED non-terminal; cap5-equivalent `eval190cap` now IN FLIGHT (attempt 1). EVAL-190_SEALED_COST_AUDIT PASS standing. No EVAL-191/192 artifacts or gate191/gate192 scripts (do NOT prebuild).

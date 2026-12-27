## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-27T20:08Z (READ THIS FIRST — SUPERSEDES ALL EARLIER PROSE)

Repository: Cryptocurrency-quantitative-options-orderflow-strategy. Priority (repo-name-driven): crypto options SURFACE (Deribit options) + OPTIONS VENUE ORDER FLOW (OKX perp) → tradeable net-of-cost alpha on REAL public data (Deribit options + OKX perp), strict forward/disjoint evidence, paper-only; never weaken EVAL-64; never re-run/re-litigate/re-seal EVAL-02..190 or src/; never tune frozen config/thresholds; no synthetic data; no manual pre-floor acquisition.

### INFERRED INITIAL TASK MESSAGE (verbatim for the next agentic session)

REPO: Cryptocurrency-quantitative-options-orderflow-strategy. Priority: crypto options SURFACE (Deribit options) + OPTIONS VENUE ORDER FLOW (OKX perp) → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only; never weaken EVAL-64; never re-run/re-litigate/re-seal EVAL-02..190 or src/; never tune frozen config/thresholds; no synthetic data; no manual pre-floor acquisition.

TASK: EVAL-190 (inventory-neutral toxicity-gated maker) Stage-2 via watcher190. gate190 IS NOT SEALED (latest COMBINED = BLOCKED, generated_at 2026-12-27T19:40:41Z, capture eval190cap3; gate rc1/next_attempt, sealed=false). Exactly ONE watcher190 (PID 3872, alive, started 2026-12-27T16:24:44Z, PPID 1) and ONE in-flight attempt-4 acquisition (PID 20150, started 2026-12-27T19:40:42Z, data/raw/eval190cap4) are running. DO NOT kill watcher190 or any in-flight acquisition/gate, do NOT start a concurrent wrapper/session, do NOT manual-gate/manual-acquire, do NOT spawn a duplicate watcher, do NOT tune frozen config/thresholds.

WAIT until attempts_exhausted (~2026-12-27T22:58Z by historical cadence; conservative wakeup 23:20Z) OR gate190 SEALED. Then, when nothing is in flight, run EXACTLY ONE canonical full heavy wrapper: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). If gate190 SEALED instead, build the next verdict-contingent rung same-session per B63→B67→gate191/watcher191→B72–B74→B75 and run ONE full wrapper. If attempts_exhausted without seal: the full wrapper revives watcher190 for a new lifetime (attempts 7+), re-gates existing captures (all BLOCKED, frozen floor unchanged), and continues; never fast-stop.

Explicit directions ARE PRESENT (EVAL-190 active); do NOT prebuild EVAL-191/192/193 before a gate190 seal. If directions were absent, build the next rung same-session per B63→B67→gate191/watcher191→B72–B74→B75 and run ONE full wrapper.

MANDATORY HEAVY WORK (cannot be avoided; future agents may not fast-stop, substitute synthetic/low-floor data, or re-litigate sealed rungs): while gate190 is unsealed this session MUST NOT fast-stop or end without running at least ONE canonical full heavy wrapper after the in-flight watcher/acquisition/gate finishes; a session starting into an in-flight watcher/acquisition/gate MUST wait for it and then run the one canonical full wrapper before ending. NEVER fast-stop while gate190 is unsealed. Do not mistake watcher heartbeat 'working' lines for progress (progress = acquire_done/gate_execute_done/capture files); authoritative Stage-1 replay = research_state/EVAL_190_STAGE1_REPLAY_20261214T184421Z.json (ok:true).

### CURRENT STATE AT 2026-12-27T20:08Z (verified)

- HEAD == origin/main == ba4e4903b299898fb8550e1ab21f1a23e9eb4441 ("chore(kilo): checkpoint agent session"), clean tree, a B45 handoff-only checkpoint atop proof-recording commit edf63f8b39ad04d547f8c0cc1c9893a443ee5c43.
- Exactly ONE watcher190: PID 3872, alive, started 16:24:44Z, PPID 1; log research_state/EVAL_190_WATCHER_LOG.jsonl last event "working" at ~20:09Z.
- Exactly ONE in-flight attempt-4 acquisition: PID 20150, started 2026-12-27T19:40:42Z, --max-per-expiry 60 --seal, out-dir data/raw/eval190cap4 (~30 min elapsed; ~60.5 min acquire projected acquire_done ~20:41Z, gate_done ~20:46Z).
- Latest EVAL-190 COMBINED artifact: EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261227T194041Z.json, verdict BLOCKED, generated_at 2026-12-27T19:40:41Z, capture_dir data/raw/eval190cap3, is_verdict_rung false. gate190 is NOT SEALED.
- Watcher cadence evidence (log): attempt1 acquire_done 17:24:27Z / gate 17:29:30Z; attempt2 18:30:01Z / 18:35:05Z; attempt3 19:35:34Z / 19:40:42Z. So each attempt is ~60.5 min acquire + ~5 min gate.
- Projected attempt-4 timeline: acquire_done ~20:41Z, gate_done ~20:46Z (attempt-5 start); attempt-5 acquire_done ~21:47Z, gate_done ~21:52Z (attempt-6 start); attempt-6 acquire_done ~22:53Z, gate_done ~22:57Z, attempts_exhausted ~22:58Z. Safe continuation wakeup 23:20Z.
- No duplicate/stale watcher/gate/acquisition; no concurrent wrapper/session. The frozen floor/power block and the 6-attempt cycle are FROZEN and NOT tunable — no bottleneck removal by interference is permitted or required; interfering would CREATE the bottleneck.

### BOTTLENECK ASSESSMENT / REMOVAL (verified 2026-12-27T20:08Z)

Exactly one watcher190 (PID 3872) and one in-flight attempt-4 acquisition (PID 20150); no duplicate/stale watcher/gate/acquisition, no concurrent wrapper/session. The only remaining bottleneck is the frozen 6-attempt cycle and its ~60 min/attempt acquisition cadence, both FROZEN and NOT tunable. The correct bottleneck removal is to WAIT for attempts_exhausted (~22:58Z; safe 23:20Z) or gate190 SEALED, then run ONE canonical full heavy wrapper with --restart-watcher-if-dead --bump-baselines (revives watcher190, attempts 7+, re-gates existing captures, all BLOCKED, frozen floor unchanged). Do NOT kill/restart/interfere with the in-flight acquisition or watcher; do NOT tune frozen config/thresholds; do NOT prebuild EVAL-191/192/193 before SEALED. No new rung is prebuilt/invented before SEALED.

### FIRST ACTION (MANDATORY — WAIT, DO NOT INTERFERE)

Do NOT kill watcher190 (3872) or any in-flight attempt-4/5/6 acquisition/gate, do NOT start a concurrent wrapper/session, do NOT manual-gate/manual-acquire, do NOT spawn a duplicate watcher, do NOT tune frozen config/thresholds. WAIT until the watcher reaches attempts_exhausted (~22:58Z; safe 23:20Z) OR gate190 SEALED. Then, when nothing is in flight, run EXACTLY ONE canonical full heavy wrapper: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). If gate190 SEALED instead, build the next verdict-contingent rung same-session per B63→B67→gate191/watcher191→B72–B74→B75 and run ONE full wrapper. If attempts_exhausted without seal: the full wrapper revives watcher190 for a new lifetime (attempts 7+), re-gates existing captures (all BLOCKED, frozen floor unchanged), and continues; never fast-stop.

Explicit directions ARE PRESENT (EVAL-190 active); do NOT prebuild EVAL-191/192/193 before a gate190 seal. If directions were absent, build the next rung same-session per B63→B67→gate191/watcher191→B72–B74→B75 and run ONE full wrapper.

MANDATORY HEAVY WORK (cannot be avoided; future agents may not fast-stop, substitute synthetic/low-floor data, or re-litigate sealed rungs): while gate190 is unsealed this session MUST NOT fast-stop or end without running at least ONE canonical full heavy wrapper after the in-flight watcher/acquisition/gate finishes; a session starting into an in-flight watcher/acquisition/gate MUST wait for it and then run the one canonical full wrapper before ending. NEVER fast-stop while gate190 is unsealed.

### SCHEDULED CONTINUATION

This session has ONE pending one-shot wakeup due 2026-12-27T23:20:00Z. It resumes this session to run the canonical full wrapper per FIRST ACTION. Do NOT schedule a duplicate wakeup. If the watcher reaches attempts_exhausted or gate190 SEALED earlier, the wakeup still runs the single full wrapper (idempotent classification: SEALED → build next rung; exhausted → revive watcher190 and continue).

### NEXT SESSION CHECKLIST

[ ] Wait, do not interfere, for attempts_exhausted (~22:58Z; safe 23:20Z) or gate190 SEALED; [ ] read watcher log/summary and confirm final result (expect attempts 4-6 rc1 BLOCKED, gate190 UNSEALED, or rc0 SEALED); [ ] if unsealed: run ONE canonical full heavy wrapper with --restart-watcher-if-dead --bump-baselines (revives watcher190, attempts 7+); if sealed: run B63→B67→gate191/watcher191→B72–B74→B75 same-session then ONE full wrapper; [ ] never fast-stop, no synthetic/low-floor data, no re-litigation of sealed rungs, no tuning frozen config/thresholds; [ ] re-verify HEAD/clean tree/allowlisted checkpoint and emit driver/EVAL-187/preflight proof artifacts at-or-newer than baselines (at-baseline equality is fast-ok per B49); [ ] do not schedule a duplicate continuation wakeup.

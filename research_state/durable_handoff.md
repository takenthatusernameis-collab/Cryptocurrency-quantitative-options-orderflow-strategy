## SINGLE DURABLE HANDOFF — INFERRED INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-26T22:57:24Z (CURRENT TOP; supersedes 2026-12-26T22:56:12Z; HEAD at write time 3a086df4062de673c2ede24631e14edb249e6fbf == origin/main, clean tracked tree; this refresh is a B45 handoff-only checkpoint atop the proven tree; .venv-deps PRESENT; watcher190 ALIVE pid 5156 on attempt 1 into data/raw/eval190cap; acquisition pid 5158 ALIVE running eval60_acquire_three_way.py --underlying BTC --underlying ETH --days 3.7 --end 2026-12-26T22:16:02Z --max-per-expiry 60 --out-dir data/raw/eval190cap --seal; data/raw/eval190cap/three_way_BTC_20261226T221602Z.json present (183,374,640 bytes, mtime 22:44:42Z; ETH still pending/processing) and NO gate_execute_done yet — attempt-1 is NOT terminal and must not be gated manually; EVAL-185 cap ABSENT expected BLOCKED/BLOCKED_NO_CAPTURE; EVAL-190 Stage-1 prereg 20261214T175919Z + replay 20261214T184421Z exist but only required once gate190 SEALED; EVAL-189 SEALED NO-GO CONFIRMED (PASS) 20261214T175742Z; last full-wrapper/proof baseline 2026-12-26T20:47:30Z at_baseline/content_ok)

## MANDATORY INITIAL TASK (first action; cannot be avoided)
The repository is `Cryptocurrency-quantitative-options-orderflow-strategy`, so the priority is the crypto options SURFACE + OPTIONS VENUE ORDER FLOW + OKX PERP ORDER FLOW → tradeable net-of-cost alpha on REAL public data (Deribit options + OKX perp), strict forward/disjoint evidence, paper-only.

HARD CONSTRAINT while attempt-1 is in flight: Do NOT run a concurrent full wrapper, gate --execute, or a second acquisition. Do NOT kill/interrupt acquisition pid 5158 or watcher190 pid 5156. Do NOT gate the incomplete capture. The BTC capture is present but the acquisition is NOT terminal.

Wait for watcher190 gate_execute_done (blocking wait or scheduled check-in), then follow the printed next_action:
- attempt-1 SEALED rc0 → terminal GO CONFIRMED / NO-GO CONFIRMED (PASS) → mandatory same-session EVAL-191 Stage-1 prereg (B63 in [gate190 seal stamp, now]) → B67 replay → frozen gate191 → watcher191 → EVAL-192 (B72-B74) → generic rungs 193+ (B75/B76) → ONE full wrapper; no permanent rc0 stop at any sealed gate.
- attempt-1 BLOCKED terminal (attempts exhausted) → ONE full wrapper (NO EVAL-191 chain — no seal).
- attempt-1 not terminal (BLOCKED with attempts remaining) → let the watcher continue to the next attempt; do NOT start a second acquisition/gate; do NOT run --execute concurrently; re-check after it settles.

When no acquisition/gate is in flight, run fast mode first (`python3 scripts/session_heavy_work.py`). If fast is STALE_OR_DIRTY/non-green for a non-in-flight reason, run EXACTLY ONE canonical full wrapper: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). Its watcher190 step will not duplicate the alive watcher (B50) and restarts exactly one watcher190 only if dead/stale; its gate190 DUE path block-waits watcher190 in-session. A green driver is NOT completion — follow the printed next_action on rc1, never stop on rc1. If fast's gate190 probe times out because an acquisition/gate is in flight, that is EXPECTED — do NOT run --execute; wait for gate_execute_done, then re-verify. Write the top timestamp BEFORE the wrapper run that proves it (B77/B80); never churn handoff as a standalone stop.

## CURRENT IN-FLIGHT STATE (removes the old bottlenecks)
- watcher190 ALIVE pid 5156 (script mtime 21:49:15Z < start, so current code) on attempt 1 — not dead and not attempt-6; log heartbeats `working`, no acquire_start/acquire_done/gate_execute_done for attempt 1 beyond the 22:16:02 acquisition start.
- acquisition pid 5158 (BTC+ETH, --days 3.7, --end 2026-12-26T22:16:02Z, --max-per-expiry 60, --out-dir data/raw/eval190cap, --seal) in flight since 22:16:02Z; data/raw/eval190cap holds three_way_BTC_20261226T221602Z.json (183 MB) with ETH still pending/processing; the capture is NOT terminal and must not be gated manually.
- .venv-deps PRESENT — not a blocker; ensure_venv verifies/rebuilds as needed, never manual-bootstrap.
- eval185cap ABSENT (expected; data-presence, not a verdict change).
- Exactly ONE watcher190 and exactly ONE acquisition — no duplicate watcher/acquisition, no orphan gate, no dead/stale-code watcher, no missing venv, no missing capture blocker, HEAD == origin/main with a clean tracked tree.

The only long-running item is the required live EVAL-190 forward capture (BTC ~183 MB, ETH/processing remains), which is NOT an inefficiency and must not be worked around, killed, or replaced by a synthetic/low-floor capture. No action stalls significant progress; the correct next step is to wait for attempt-1 to settle and then execute the mandatory chain below.

## NEXT FOCUS CAMPAIGN (MANDATORY — cannot be avoided; no future agent may fast-stop, substitute a synthetic/low-floor capture, or re-litigate a sealed rung)
EVAL-190 inventory-neutral toxicity-gated maker completion via watcher190 attempt-1 (current, acquisition in flight), then the B69-B76 chain only if gate190 SEALED (EVAL-191 Stage-1 prereg → B67 replay → gate191 → watcher191 → EVAL-192 B72-B74), then generic rungs 193+ (B75/B76).

Standing: fast mode first when no acquisition/gate is in flight; exactly one canonical full wrapper only when fast is stale/non-green for a non-in-flight reason or a sealed gate mandates the chain; never fast-stop on a green driver alone; never prebuild EVAL-191/192/193 before SEALED; write the top timestamp BEFORE the wrapper run that proves it (B77/B80); never churn handoff as a standalone stop. A green driver is NOT completion — follow the printed next_action on rc1, never stop on rc1.

Sequence checkpoints: gate190 seal stamp → B63 prereg (non-empty prereg_id, parseable generated_at, non-empty hypothesis) → B67 replay (non-empty replay_id, ok:true, is_verdict_rung:false, generated_at in [seal_stamp, now]) → gate191/watcher191 alive/ok → B72-B74 EVAL-192 → B75 generic successor. A required rung missing its preregistration, replay, frozen-contract gate, or watcher is rc1: build it same-session, then one full wrapper.

A future session may not fast-stop on a green driver alone, may not substitute synthetic/low-floor data, may not re-litigate a sealed rung, and may not prebuild 191/192/193 before SEALED; the only permitted fast path is when no acquisition/gate is in flight and fast mode is green with every required successor probe true (B68-B76), otherwise exactly one full wrapper.

## PRIORITY (repository-name-driven)
Cryptocurrency-quantitative-options-orderflow-strategy → crypto options SURFACE + OPTIONS VENUE ORDER FLOW + OKX PERP ORDER FLOW → tradeable net-of-cost alpha on REAL public data (Deribit options + OKX perp), strict forward/disjoint evidence, paper-only, never weaken the EVAL-64 floor, never re-run/re-litigate/re-seal sealed EVAL-02..190 or `src/`; never tune frozen config/thresholds; never manual-acquire pre-floor; no synthetic data.

## HARD CONSTRAINTS (unchanged + in-flight)
no synthetic data; paper-only; never weaken EVAL-64 floor; never re-run/re-litigate/re-seal sealed EVAL-02..190 or `src/`; never manual-acquire pre-floor; never tune frozen config/thresholds; never manual-bootstrap .venv-deps; no fake proof commit; no hand-edit allowlist; no delete evidence; no concurrent wrappers; no duplicate/kill watcher190 or gate/acquisition while in flight; exactly one watcher190 and at most one acquisition per attempt; while attempt-1 is in flight, do not gate the incomplete capture or start a concurrent wrapper; do not kill acquisition pid 5158 or watcher190 pid 5156.

(End of file)

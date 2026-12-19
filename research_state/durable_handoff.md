# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-19T05:44:34Z

This 05:44:34Z block is the binding initial task message; it supersedes the 05:41:02Z block (and all prior blocks).

Repo-name priority (inferred from `Cryptocurrency-quantitative-options-orderflow-strategy`):
(1) cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data;
(2) strict forward/disjoint evidence and paper-only execution;
(3) never weaken the EVAL-64 floor;
(4) never re-run, re-litigate, or re-seal sealed forms EVAL-02..189; no `src/` edits; no synthetic data; never tune frozen config/thresholds;
(5) never manual-bootstrap `.venv-deps` (wrapper `ensure_venv()` auto-rebuilds).

Sealed history: EVAL-02..66 on-charter ladder closed (EVAL-67/68/69 predictive GO; EVAL-70..183 sealed; EVAL-63 never sealed), EVAL-184/185/186/188/189 sealed traded-form NO-GO CONFIRMED (PASS), EVAL-187 a non-verdict readiness audit; EVAL-186 COMBINED remains sealed NO-GO CONFIRMED (PASS) 20261126T021741Z; EVAL-190 is the sole active campaign (gate190 NOT SEALED — latest sealed COMBINED `EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED_20261218T211811Z` verdict BLOCKED fill starvation, non-terminal).

BINDING CAMPAIGN: EVAL-190 Stage-2 (inventory-neutral toxicity-gated maker) → terminal gate190 → B69-B76 succession (EVAL-191 Stage-1 prereg + replay, gate191 + watcher191, EVAL-192 Stage-1 prereg + replay + gate192/watcher192, then B75 generic successor engine rungs 193+). The wrapper's B69-B76/B75 generic successor engine is the anti-avoidance guarantee: no SEALED gate at any rung is a permanent rc0 stop, and a preregistration without its replay, or a replay without its successor, is never a fast-stop. Explicit directions ARE present — do NOT substitute a new campaign; the generic successor engine is the standing guarantee that future agents cannot avoid heavy working (fast rc0 is mechanically impossible while any required rung is missing, out of window, or has a dead/stale watcher). Do NOT prebuild EVAL-191/192/193 before gate190 SEALED (stamps must lie in [gate190 terminal-seal stamp, now]).

BOTTLENECKS REMOVED (prior sessions): duplicate watcher190 and duplicate concurrent `eval60_acquire_three_way` acquisitions writing to the same sealed dir were stopped; exactly ONE watcher190 (PID 3503) remains. No peer-side bottleneck: no duplicates, no stale watcher, no dead audit. (Note: PID 4808 was the kilo background-runner, not the watcher; it has exited.)

BOTTLENECK NOW (this session, 05:44:34Z): HEAD is `69b106ab7` — two non-allowlisted `chore(kilo): checkpoint agent session` commits (`18c864a92`, `69b106ab7`) atop proof-recording `b47426efb`/B45 `829483950`. HEAD is NOT the proof-recording commit and NOT a clean B45-allowlisted/B48-checkpointed-atop-proof checkpoint with `proof_commit`. Per B77 the handoff top (05:44:34Z) is > proven baseline 05:30:55Z and therefore UNPROVEN; this mechanically forces the full wrapper (no fast rc0) once acquisition completes. Do NOT write this top as a standalone checkpoint; it must be proven by the next full wrapper run per B81.

CURRENT STATE (2026-12-19T05:44:34Z):
- HEAD == `69b106ab7` (NOT origin/main proof-recording `b47426efb`; tree clean). Fast rc0 `COMPLETED_AT_HEAD`/`FRESH_PROOFS` was true for proven top 05:25:00Z (< baseline 05:30:55Z). This 05:44:34Z top is UNPROVEN per B77.
- Proofs standing: EVAL-190 Stage-0 sealed cost audit PASS (2026-12-12T10:36:18Z) + Stage-1 prereg (20261214T175919Z) + replay (20261214T184421Z); EVAL-187 PASS (regenerated 2026-12-19T05:30:55Z); gate189 SEALED NO-GO CONFIRMED (PASS); gate190 NOT SEALED (WAIT_CAPTURE rc10, non-terminal).
- watcher190 ALIVE (PID 3503) on current code, not stale; cap3 acquisition COMPLETED (`data/raw/eval190cap` now holds BTC + ETH `three_way_*_20261219T043703Z.json`). A NEW acquisition PID 10032 (`eval60_acquire_three_way ... --out-dir data/raw/eval190cap2 --seal`, end 2026-12-19T05:43:45Z) is IN FLIGHT — do NOT interrupt watcher190 or this acquisition. watcher190 auto-advances cap→gate unattended once acquisition completes.
- Full wrapper last ran green (05:30:55Z) committed+pushed as proof-recording `b47426efba63bd77839264e448289089984b2485`.

NEXT ACTIONS (binding, in order):
0. Do NOT interrupt watcher190 (PID 3503) or the in-flight acquisition PID 10032 (`data/raw/eval190cap2 --seal`). When the acquisition completes and no acquisition is in flight, re-run exactly ONE full wrapper per B81: `python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines` (bash timeout=1800000). It bumps baselines newer than this 05:44:34Z top and commits the green output (including this handoff) as `proof-recording:`; push. Then re-run fast and accept ONLY rc0 `COMPLETED_AT_HEAD`/`FRESH_PROOFS` with `overall_ok:true` and all B68-B76 required fields. Never stop on rc1. Do NOT prebuild EVAL-191/192/193 before gate190 SEALED.
1. watcher190 auto-advances cap→gate; restart only if dead/exhausted with `--max-attempts 1000` and no acquisition in flight (never mid-acquisition). Once cap3/eval190cap2 completes and gate190 lands BLOCKED_RECORDED (expected under fill starvation, non-terminal) or SEALED (terminal), watcher190 auto-advances. Keep re-executing only on fresh strictly-forward captures until terminal SEALED GO/NO-GO.
2. When gate190 SEALS rc0 (terminal) in a later session, run the mandatory B69-B76 succession: (a) EVAL-191 Stage-1 preregistration (B63 shape in [gate190 terminal-seal stamp, now]) + B67-shape replay; (b) frozen gate191 (WAIT_CAPTURE rc10/SEALED rc0/DUE rc30/BLOCKED_RECORDED rc1) + exactly one watcher191; (c) EVAL-192 Stage-1 prereg + replay + gate192/watcher192 (B72-B74); (d) B75 generic successor engine rungs 193+ (B76). Build every missing required piece same-session, then exactly ONE full wrapper (canonical flags `--execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`, bash timeout=1800000), commit the green output as `proof-recording:`, re-run fast, accept only rc0; never stop on rc1.
3. Persistence: HEAD == origin/main and the tree clean after the proof-recording commit (this handoff edit is allowlisted B45 atop proof once the full wrapper commits it).
4. Do NOT idle-wait past the next check; watcher190 handles post-floor acquisition/gate unattended.

Frozen Stage-2 config unchanged: z_gate 1.5, z_kill 3.0, hedge_fee_bps 5.0, maker_fee_bps 0.0, quote_size 1.0, max_inventory 2.0, flatten_at_bar_end true, quote_skew inventory_reducing_only_when_held, entry_only_when_flat true, eval_half 0.5, zwindow 20, min_pooled_eval_bars 790, min_treatment_fills_per_underlying 30; acquisition --max-per-expiry 60 after the floor.

The next focus campaign: EVAL-190 Stage-2 → terminal gate190 → B69-B76 succession (EVAL-191, EVAL-192, then B75 generic rungs 193+). The deliverable is the Stage-2 window; watcher190 handles post-floor acquisition/gate unattended. Explicit directions are present, so no substitute campaign is built; the B69-B76/B75 generic successor engine is the anti-avoidance guarantee — future agents cannot avoid heavy working because the wrapper mechanically makes fast rc0 impossible while any required rung is missing, out of window, or has a dead/stale watcher. Never manual-acquire pre-floor, never tune frozen config/thresholds, never manual-bootstrap .venv-deps, never re-run/re-litigate/re-seal EVAL-02..189 or src/, no synthetic data, no EVAL-64 floor weakening, paper-only.

single worktree/single session; board only main, no peer sessions/blockers. Do NOT idle-wait past the next check; watcher190 handles post-floor acquisition/gate unattended.

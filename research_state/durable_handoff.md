# SINGLE DURABLE HANDOFF — READ FIRST (the only actionable handoff)

## INITIAL TASK MESSAGE FOR THE NEXT AGENTIC SESSION — 2026-12-17T11:34:38Z

Charter inferred from the repository name `Cryptocurrency-quantitative-options-orderflow-strategy`: cryptocurrency quantitative options surface + options order-flow → tradeable, net-of-cost alpha on REAL public data. Paper-only. Never synthetic. Never weaken the EVAL-64 floor. Never re-run or re-tune a sealed form (EVAL-02..189); no `src/` edits.

The next focus is the crypto options order-flow surface: the frozen EVAL-190 Stage-2 inventory-neutral toxicity-gated maker on a strictly forward, disjoint real BTC+ETH capture, via watcher190 after the earliest eligible trailing-window end 2026-12-18T17:59:19Z (prereg 20261214T175919Z + 3.7d + 0.3d safety). Live rung: EVAL-190 Stage-2 only. Sealed ladder: EVAL-67/68/69 predictive/traded rungs, EVAL-70..183 surface rungs, through EVAL-186/188/189 traded NO-GO (all sealed; EVAL-186 COMBINED `NO-GO CONFIRMED (PASS)` 20261126T021741Z; EVAL-188 20261210T120158Z; EVAL-189 20261214T175742Z, filtered pooled Sharpe -1.841368).

Explicit directions ARE present (EVAL-190 Stage-2 via watcher190 + B68 successor + B69-B74 explicit same-session succession + B75+B76 generic rungs 193+ unbounded), so NO substitute campaign is invented and NO future preregistration is peeked early (B63/B65 window [seal_stamp, now] fails closed). The sole live campaign is the EVAL-190 Dec-18 Stage-2 window via watcher190, with mandatory same-session B69-B74 succession and B75/B76 rungs 193+ after seal. This handoff is the single authoritative durable handoff; the heavy-work driver is the only queue. The heavy-work obligation cannot be skipped: run fast mode every session; one full wrapper on any rc1/STALE_OR_DIRTY; the B69-B74 succession the same session the gate190 seal lands; proofs expire every 24 h (B46) so at least one full wrapper runs per day; B47 whole-tree dirty scan forces the full wrapper on any non-proof-path edit; B50 refuses non-canonical --execute and blocks duplicate watchers; B59/B60 flag stale-code watchers incl. in-process gate modules; B58 flags a dead EVAL-190 audit; B62/B63 reject placeholder preregistrations.

## SESSION STATE (2026-12-17T11:34Z)

Clean tree; HEAD == origin/main == proof-recording commit `81011e0c23acd68917b2ee8f6d5cf290b2dadb15` (full-wrapper green 2026-12-17T11:27:30Z, baseline bumped, 2484 targeted + 27 diagnostics tests, gate189 SEALED, gate190 WAIT_CAPTURE rc10); chain includes checkpoint `1d8830936` atop proof `81011e0` and B45 handoff-only refresh `ef2bed996`. `.venv-deps` present but INCOMPLETE — `.venv-deps/bin/python3` and `.venv-deps/bin/python` are missing → `venv_ok:false` (B55 bottleneck; wrapper `ensure_venv()`/B1 auto-rebuilds on the full wrapper; never manual-bootstrap). This session's fast mode did NOT complete cleanly because venv_ok is false.

BOTTLENECKS (block progress until removed — remove via ONE full wrapper):
1. venv incomplete (`venv_ok:false`) — fixed by full wrapper `ensure_venv()` (B1).
2. watcher190 DEAD — no watcher process running now (last heartbeat `2026-12-17T11:37:27Z` "working" in `research_state/EVAL_190_WATCHER_LOG.jsonl`; pid 3541 from the prior handoff is gone). Fixed by full wrapper `--restart-watcher-if-dead` watcher190 step (B68/B59/B60), which revives/replaces exactly one watcher190 on current code.
These are the only inefficiencies; the frozen Dec-18 acquisition floor is a schedule constraint owned by watcher190, not a session inefficiency — do not manual-acquire pre-floor, never tune frozen config/thresholds, never idle-wait for Dec-18.

EVAL-190 artifacts STANDING (verified this session): Stage-0 sealed cost audit PASS (`EVAL_190_SEALED_COST_AUDIT.json`, ok:true, is_verdict_rung:false, generated 2026-12-12T10:36:18Z); Stage-1 preregistration `EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z.json` (B63 shape: non-empty prereg_id, parseable generated_at, non-empty hypothesis — not a placeholder); Stage-1 replay `EVAL_190_STAGE1_REPLAY_20261214T184421Z.json` (B67 shape: non-empty replay_id, ok:true, is_verdict_rung:false, generated 2026-12-14T18:44:21Z in [gate189 seal, now]); EVAL-190 successor standing (B68). No `data/raw/eval190cap` yet — floor not reached; acquisition clamps `--end` to acquisition_not_before. No `data/raw/eval185cap` (step4 BLOCKED / step5 BLOCKED_NO_CAPTURE expected data-presence, not verdict changes).

The 2026-12-18T19:00:00Z succession wakeup status must be verified at session start; if absent/not fired and clock is past 2026-12-18T19:00:00Z, run the gate190 check immediately and re-arm if absent. Watcher190 owns Stage-2 after the floor: it acquires --max-per-expiry 60 and seals via gate --execute on fresh eval190capN (BLOCKED_RECORDED -> eval190capN+1).

## FIRST ACTION (seconds only)

Remove bottlenecks first — run ONE full wrapper (bash timeout=1800000):
`python3 scripts/session_heavy_work.py --execute --with-driver --with-runner --restart-watcher-if-dead --bump-baselines`
Require summary `overall_ok:true` rc 0, `venv_ok:true` (B55), `watcher190_ok:true` (alive, code_stale:false, sleeping to 2026-12-18T17:59:19Z), `gate189_ok_to_stop:true` SEALED, `gate190_ok_to_stop:true` WAIT_CAPTURE rc10, `eval190_ok:true` (Stage-0 audit PASS standing). Commit the green output so the tree is clean.

Then fast mode: `python3 scripts/session_heavy_work.py` (B43..B80). Require rc0 `COMPLETED_AT_HEAD` overall_ok:true. After a green fast run, stop without rerunning --execute; do not idle-wait for Dec-18. Never rerun --execute on a clean tree unless fast mode prints rc1 (B6).

## MANDATORY POST-SEAL SUCCESSION (same session the seal lands; never deferred)

At/after 2026-12-18T19:00:00Z check gate190: if SEALED, execute the mandatory same-session B69-B74 succession in-session and run one full wrapper; if still WAIT_CAPTURE, verify watcher190 alive, run fast mode (full wrapper only if rc1 or proofs expired), and re-arm the 19:00Z check — never manual-acquire pre-floor. If the wakeup is absent/not fired at session start and the clock is past 2026-12-18T19:00:00Z, run this check immediately; if absent, re-arm it.

(a) EVAL-191 Stage-1 preregistration (B63 shape: non-empty `prereg_id`, parseable `generated_at`, non-empty `hypothesis`; stamp in [gate190 seal stamp, now]) + B67-shape replay `EVAL_191_STAGE1_REPLAY_*.json` (non-empty `replay_id`, `ok:true`, `is_verdict_rung:false`, parseable `generated_at` in [seal stamp, now]); (b) gate191 frozen WAIT_CAPTURE rc10/SEALED rc0/DUE rc30/BLOCKED_RECORDED rc1 contract + watcher191 (B71), revived to exactly one; (c) EVAL-192 Stage-1 prereg + replay + gate192/watcher192 (B72-B74); (d) B75 generic successor engine rungs 193.. unbounded (B76), each rung required/contingent exactly as B75 states. A preregistration without its replay, or a replay without its successor, can never be a permanent rc0 stop; no SEALED gate at any rung is a permanent rc0 stop.

## TL;DR (binding)

Proof commit `81011e0c23acd68917b2ee8f6d5cf290b2dadb15` (full-wrapper green 2026-12-17T11:27:30Z, baseline bumped); initial message 2026-12-17T11:34:38Z; HEAD == origin/main == current B45 handoff-only refresh `ef2bed996` (chain: checkpoint `1d8830936` atop proof `81011e0`); watcher190 DEAD (revive via full wrapper --restart-watcher-if-dead); venv INCOMPLETE (`venv_ok:false`, rebuild via full wrapper ensure_venv B1); fast mode NOT yet green this session (venv_ok false); gate189 SEALED rc0, gate190 WAIT_CAPTURE rc10 ok_to_stop:true, EVAL-190 Stage-0 audit PASS standing, Stage-1 prereg 20261214T175919Z + replay EVAL_190_STAGE1_REPLAY_20261214T184421Z standing, EVAL-187 readiness PASS standing; sole live campaign is the EVAL-190 Dec-18 Stage-2 window via watcher190, with mandatory same-session B69-B74 succession and B75+B76 rungs 193+ after seal; no substitute campaign invented (explicit directions present); single session/worktree, no other heavy processes; proofs expire every 24 h (B46) so at least one full wrapper runs per day; never rerun --execute on a clean tree unless fast mode prints rc1.

(Remove bottlenecks via the full wrapper above before any further progress; the Dec-18 floor is a watcher190 schedule constraint, not fixable this session.)

(End of file)

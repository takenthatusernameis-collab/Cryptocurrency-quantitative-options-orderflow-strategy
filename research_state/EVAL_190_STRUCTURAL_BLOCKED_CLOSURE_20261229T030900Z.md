# EVAL-190 STRUCTURAL BLOCKED — closure (2026-12-29T03:09:06Z)

**Verdict: STRUCTURAL_BLOCKED — never NO-GO.** This is a decision-gate record, not a
terminal verdict rung and not a replacement for EVAL-186.

## Decision gate
Does any real forward/disjoint window have >=2000 ETH option trades **and** treatment
power (>=30 fills/underlying, nonzero return bars)? **No.**

| window | ETH option trades | floor (2000) | treatment power | gate |
|---|---|---|---|---|
| `data/raw/eval190cap` (2026-12-25T07:45:41Z→2026-12-29T00:33:41Z) | 1,869 | false | false (fills 3/2, 0 nonzero bars) | BLOCKED (`...T014317Z`) |
| `data/raw/eval190cap2` (2026-12-25T08:42:17Z→2026-12-29T01:30:17Z) | 0 (empty 1,200 B) | false | false | BLOCKED (`...T020553Z`) |
| `data/raw/eval190cap3` (attempt, end 2026-12-29T02:17:00Z) | 1,873 (BTC 3,859) | false | not gated (OKX leg incomplete; partial removed) | not gated |

## Conclusion
The ETH option floor is missed by 127–131 trades in every complete window and the
treatment arm is flat (0 nonzero return bars). This is genuine ETH option-liquidity /
data scarcity plus a flat treatment arm — **not** a code bug, **not** tunable, **not**
fixed by re-acquisition. No compliant window exists.

## Directives (binding)
- Do **not** acquire cap4–cap6 or run a blind cap3–6 loop.
- Do **not** revive the blind watcher190 for further acquisition.
- Do **not** build EVAL-191/192 prereg/replay/gate/watcher: they are verdict-contingent
  and require gate190 SEALED, which structural BLOCKED never yields.
- Do **not** tune the floor/thresholds, use synthetic/offline data, or manual-acquire pre-floor.
- Do **not** treat BLOCKED as NO-GO.
- Only if a genuinely compliant forward/disjoint window is sourced without tuning the floor
  or synthetic data: acquire that ONE window with exactly one watcher and run the gate once.
  Otherwise close EVAL-190 as STRUCTURAL_BLOCKED and pivot to a NEW, explicitly non-substitute
  direction that does not depend on the ETH option floor.

## Next focus campaign
Run the mandatory regression/readiness suite (driver 2484 targeted + 27 diagnostics, EVAL-187
readiness audit, pytest, idempotent phaseb gates 184/185/186/189, preflight data-presence
BLOCKED expected). The wrapper successor engine stays gated on gate190 SEALED, so future
agents must not fast-stop or fabricate a successor while gate190 is structurally BLOCKED.
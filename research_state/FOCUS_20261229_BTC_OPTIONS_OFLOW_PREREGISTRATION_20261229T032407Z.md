# FOCUS-20261229 — BTC options order-flow predictive preregistration (2026-12-29T03:24:07Z)

**Status:** fresh, non-verdict Stage-1 preregistration (`is_verdict_rung:false`). It is **not** EVAL-191/192/193, **not** a successor to EVAL-190, and **not** a substitute for EVAL-186/190. EVAL-190 remains `STRUCTURAL_BLOCKED`, never `NO-GO`.

## Why this campaign

The repo is `Cryptocurrency-quantitative-options-orderflow-strategy`: crypto options SURFACE (Deribit) + OPTIONS VENUE ORDER FLOW (OKX perp) → tradeable net-of-cost alpha on REAL public data, strict forward/disjoint evidence, paper-only. EVAL-190's ETH option floor is structurally short (1,869/1,873 < 2,000; cap2 empty) and its treatment arm is flat, so re-acquiring ETH is not a compliant path. BTC options are liquid (cap3: 3,859 BTC option trades). This fresh campaign uses BTC options and its own preregistered data/power floor; it does not use or tune the frozen EVAL-190 `MIN_OPTION_TRADES=2000` ETH floor.

## Hypothesis

Real BTC options order-flow/toxicity signals (OFI, toxicity z-score, trade size/sign, cross-venue basis) predict forward ATM implied-volatility, realized-volatility, and hedging-demand moves out of sample with a net-of-cost edge after purged/embargoed splits and block bootstrap/permutation controls. This is a **predictive** campaign, not a traded-form maker/taker test, and it is not a substitute for EVAL-190's inventory-neutral maker or EVAL-186's fresh-window replication.

## Design (frozen)

- **Primary endpoint:** out-of-sample rank IC / block-bootstrap one-sided `p<0.05` on forward 300s ATM IV change, with >=200 non-overlapping evaluation bars and purged/embargoed splits.
- **Co-primary:** predictive R² improvement over the frozen control (95% block-bootstrap CI excluding 0) and forward 900s realized-vol/hedging-demand proxy rank IC with the same controls.
- **Features:** OFI, toxicity z, trade size/sign, cross-venue basis. **Labels:** fwd 300s ATM IV change, fwd 900s RV change, fwd 900s hedging-demand proxy. **Bar:** 300s; **eval_half:** 0.5; **zwindow:** 20; **seeds:** 20261126; **reps:** 2000 permutation / 2000 bootstrap; **block:** 5; **min eval bars:** 200; **purge/embargo:** 900s.
- **Data:** real public Deribit options surface + OKX perp trades/candles only; sealed EVAL captures and cap3 BTC are Stage-1 fixtures only; Stage-2 must be a fresh, strictly-forward, disjoint BTC three-way capture (3.7 days, `--max-per-expiry 60`), earliest eligible end `generated_at + 3.7d + 0.3d safety`. No synthetic/offline data; no manual pre-floor acquisition; no tuning the frozen EVAL-190 floor/thresholds; no re-running/re-litigating/re-sealing sealed EVAL-02..190 or `src/`.
- **Stage-1:** build the replay/feature/label pipeline on sealed captures only, with bundled tests (purge/embargo boundaries, bootstrap/permutation determinism, label construction, endpoint computation to rounding). Emits no GO/NO-GO and never reads the Stage-2 capture.
- **Stage-2 gate:** predictive only. GO CONFIRMED if the primary endpoint passes and at least one co-primary passes with its CI excluding 0. NO-GO CONFIRMED (PASS) if the preregistered falsification passes. Otherwise BLOCKED/underpowered, never NO-GO. A traded-form follow-up requires a separate fresh preregistration.
- **Heavy path:** preregistration → data-feasibility audit → Stage-1 replay with tests → frozen-contract gate (`WAIT_CAPTURE` rc10 / `SEALED` rc0 / `DUE` rc30 / `BLOCKED_RECORDED` rc1) + exactly one persistent watcher on current code → one full wrapper after the gate reaches a terminal or a required rung is missing. Never fast-stop before that; missing a required rung = build it same-session, then one full wrapper.
- **No-escape:** never fast-stop on a preregistration without its Stage-1 replay; never treat BLOCKED/underpowered as NO-GO; never tune frozen config/thresholds; never synthetic/offline; never manual-acquire pre-floor; never a second watcher; never re-run/re-litigate/re-seal sealed EVAL-02..190 or `src/`. No SEALED gate at any rung can ever be a permanent rc0 stop.

## Next session action

Run fast mode first (expect `STALE_OR_DIRTY` rc1; the generic DUE/acquire `next_action` is superseded by the EVAL-190 structural-BLOCKED closure), run the mandatory regression/readiness suite, then build this campaign's data-feasibility audit and Stage-1 replay. Do not build EVAL-191/192/193 and do not revive watcher190. Only a genuinely compliant forward/disjoint BTC window sourced without tuning the floor or synthetic data may be acquired with exactly one watcher and gated once; otherwise close EVAL-190 as `STRUCTURAL_BLOCKED` and continue the fresh campaign.

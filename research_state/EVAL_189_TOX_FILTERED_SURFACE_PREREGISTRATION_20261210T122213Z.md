# EVAL_189_TOX_FILTERED_SURFACE_PREREGISTRATION - EVAL-189 toxicity-filtered surface taker preregistration

- Generated: `2026-12-10T12:22:13Z`
- Task: `EVAL189-TOX-FILTERED-SURFACE-TAKER`
- Capture dir: `/home/runner/work/Cryptocurrency-quantitative-options-orderflow-strategy/Cryptocurrency-quantitative-options-orderflow-strategy/data/raw`
- Underlyings: `['BTC', 'ETH']`
- Arms: `['unconditional', 'filtered']`

## Hypothesis

Sealed evidence: unconditional surface taker NO-GO (EVAL-184/185/186, 0/45 grid configs) and toxicity-gated ATM-straddle maker NO-GO (EVAL-188, terminal 20261210T120158Z; gated fills 7 BTC / 4 ETH -- the maker crossing form is power-starved). EVAL-189 tests the remaining structurally distinct combination: keep the sealed EVAL-184 taker form but take positions only when causal sealed EVAL-67 toxicity is low (z < 1.5), flat otherwise. Adverse-selection filtering is applied to entry, per bar, so fill counts stay per-bar adequate.

## Stage-1 spec

Per existing real capture: EVAL-184 skew surface states (300s bars), EVAL-62 mark-path net-of-cost returns for both arms; filtered arm zeroes side/exposure at bars whose causal toxicity expanding-z >= z_gate before the cost model runs. Chronological split per capture: first 50% calibration, second 50% evaluation. Stage-1 emits no GO/NO-GO and tunes nothing.

## Frozen configuration

| key | value |
|---|---|
| surface_signal | skew |
| bar_seconds | 300.0 |
| z_gate | 1.5 |
| z_kill | 3.0 |
| hedge_fee_bps | 5.0 |
| eval_half | 0.5 |
| zwindow | 20 |
| permutation_seed | 20261126 |
| permutation_reps | 2000 |
| bootstrap_reps | 2000 |
| bootstrap_block | 5 |
| min_pooled_eval_bars | 790 |

## Stage-2 GO bar (preregistered)

Filtered arm net-of-cost Sharpe > 0 on BTC and ETH and pooled; paired permutation (filtered vs unconditional) pooled p < 0.05; block-bootstrap 95% CI lower > 0; BH-FDR alpha=0.1 any-reject across per-underlying p-values; nonzero positions > 0 per underlying; fractional max drawdown <= 0.20; pooled eval bars >= 790; EVAL-64 floor on both underlyings; window start strictly after 2026-12-10T10:57:14Z and disjoint from all sealed windows incl. both EVAL-188 windows. Else NO-GO CONFIRMED (PASS); floor/disjoint/power fail seals BLOCKED (non-terminal, retry fresh capture).

Preregistration frozen before Stage-1 evaluation outputs are inspected.

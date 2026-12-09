# EVAL_188_TOX_GATED_LIQUIDITY_PREREGISTRATION - EVAL-188 toxicity-gated liquidity provision preregistration

- Generated: `2026-12-09T23:35:51Z`
- Task: `EVAL188-TOX-GATED-LIQUIDITY-REPLAY`
- Capture dir: `/home/runner/work/Cryptocurrency-quantitative-options-orderflow-strategy/Cryptocurrency-quantitative-options-orderflow-strategy/data/raw`
- Underlyings: `['BTC', 'ETH']`
- Arms: `['ungated', 'gated', 'taker_baseline']`

## Hypothesis

Earning the ATM-straddle spread as a maker, gated by sealed EVAL-67 options order-flow toxicity, turns an execution cost that killed every sealed taker form (EVAL-69/184/185/186) into revenue. The gated arm quotes only when adverse-selection risk is low and flattens on toxicity spikes; net-of-cost Sharpe > 0 on both underlyings (pooled) is the Stage-2 GO bar.

## Stage-1 spec

Replay quotes at the real snapshot ATM straddle bid/ask (front expiry, common strike nearest spot). A fill occurs only when a real aggressor option trade in the capture crosses our posted quote at our quote price (conservative crossing rule). Delta-hedge on the perpetual 5m bars at the preregistered taker fee; mark-to-mid exit. Chronological split per capture: first 50% calibration-inspection only, second 50% evaluation; no threshold tuning on evaluation bars. Stage-1 emits no GO/NO-GO.

## Frozen configuration

| key | value |
|---|---|
| quote_size | 1.0 |
| max_inventory | 2.0 |
| z_gate | 1.5 |
| z_kill | 3.0 |
| hedge_fee_bps | 5.0 |
| maker_fee_bps | 0.0 |
| markout_horizons_s | [60, 300] |
| eval_half | 0.5 |
| bar_seconds | 300.0 |
| tox_signal | tox |
| zwindow | 20 |
| permutation_seed | 20261126 |
| permutation_reps | 2000 |
| bootstrap_reps | 2000 |
| bootstrap_block | 5 |

## Stage-2 GO bar (preregistered)

Gated arm net-of-cost Sharpe > 0 on BTC and ETH and pooled; paired permutation p < 0.05 (gated > ungated); block-bootstrap 95% CI lower > 0; nonzero fills > 0; max drawdown <= 0.20; EVAL-64 floor + strict forward disjointness on the Stage-2 capture.

Preregistration frozen before Stage-1 evaluation outputs are inspected.

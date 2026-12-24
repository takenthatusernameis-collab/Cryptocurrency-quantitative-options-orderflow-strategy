# EVAL_190_INVENTORY_NEUTRAL_MAKER_COMBINED - EVAL-190 Stage-2 verdict

- Generated: `2026-12-24T02:24:05Z`
- Task: `EVAL190-INVENTORY-NEUTRAL-TOX-GATED-MAKER`
- Verdict: `BLOCKED`
- Captures: `2`

## GO-bar checks

- underlyings_present: `True`
- floor_ok: `False`
- forward_disjoint_ok: `True`
- power_ok: `False`
- pooled_eval_bars: `1000`
- min_pooled_eval_bars: `790`
- treatment_fills_power_ok: `False`
- n_fills_treatment_per_underlying: `{'BTC': 1, 'ETH': 1}`
- min_treatment_fills_per_underlying: `30`
- n_nonzero_return_bars_treatment_per_underlying: `{'BTC': 0, 'ETH': 0}`
- treatment_sharpe_btc: `0.0`
- treatment_sharpe_eth: `0.0`
- treatment_sharpe_pooled: `0.0`
- sharpe_all_positive: `False`
- residual_inventory_pnl_treatment_pooled_usd: `-121.569875`
- residual_nonnegative_pooled: `False`
- nonzero_returns_positive: `False`
- fractional_max_drawdown: `0.0`
- drawdown_ok: `True`
- paired_permutation_pooled: `{'observed_mean_diff': -3.49e-06, 'p_value': 0.66366817, 'reps': 2000}`
- permutation_ok: `False`
- block_bootstrap_ci_treatment_mean_return: `[0.0, 0.0]`
- bootstrap_ok: `False`
- bh_fdr_any_reject_alpha_0.1: `False`
- per_underlying_permutation_pvalues: `[0.48725637, 0.66166917]`

EVAL-190 Stage-2 verdict on a strictly-forward fresh capture with the frozen Stage-1 configuration. GO CONFIRMED only if every preregistered GO-bar check passes (treatment Sharpe positive on BTC/ETH/pooled, pooled residual inventory P&L >= 0, permutation p<0.05, bootstrap CI lower>0, BH-FDR any-reject, power, drawdown); BLOCKED (never NO-GO) when floor, disjointness, or power fails.

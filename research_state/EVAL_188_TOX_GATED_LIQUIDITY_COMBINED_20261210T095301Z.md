# EVAL_188_TOX_GATED_LIQUIDITY_COMBINED - EVAL-188 Stage-2 verdict

- Generated: `2026-12-10T09:53:01Z`
- Task: `EVAL188-TOX-GATED-LIQUIDITY-PROVISION`
- Verdict: `BLOCKED`
- Captures: `2`

## GO-bar checks

- underlyings_present: `True`
- floor_ok: `False`
- forward_disjoint_ok: `True`
- power_ok: `True`
- pooled_eval_bars: `1000`
- min_pooled_eval_bars: `790`
- gated_sharpe_btc: `0.0`
- gated_sharpe_eth: `0.0`
- gated_sharpe_pooled: `0.0`
- sharpe_all_positive: `False`
- n_fills_gated_per_underlying: `{'BTC': 0, 'ETH': 0}`
- fills_positive: `False`
- fractional_max_drawdown: `0.0`
- drawdown_ok: `True`
- paired_permutation_pooled: `{'observed_mean_diff': 0.0, 'p_value': 1.0, 'reps': 2000}`
- permutation_ok: `False`
- block_bootstrap_ci_gated_mean_return: `[0.0, 0.0]`
- bootstrap_ok: `False`
- bh_fdr_any_reject_alpha_0.1: `False`
- per_underlying_permutation_pvalues: `[1.0, 1.0]`

EVAL-188 Stage-2 verdict on a strictly-forward fresh capture with the frozen Stage-1 configuration. GO CONFIRMED only if every preregistered GO-bar check passes; BLOCKED (never NO-GO) when floor, disjointness, or power fails.

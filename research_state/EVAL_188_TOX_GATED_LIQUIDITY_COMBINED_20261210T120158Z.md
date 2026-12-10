# EVAL_188_TOX_GATED_LIQUIDITY_COMBINED - EVAL-188 Stage-2 verdict

- Generated: `2026-12-10T12:01:58Z`
- Task: `EVAL188-TOX-GATED-LIQUIDITY-PROVISION`
- Verdict: `NO-GO CONFIRMED (PASS)`
- Captures: `2`

## GO-bar checks

- underlyings_present: `True`
- floor_ok: `True`
- forward_disjoint_ok: `True`
- power_ok: `True`
- pooled_eval_bars: `1000`
- min_pooled_eval_bars: `790`
- gated_sharpe_btc: `0.90193`
- gated_sharpe_eth: `-0.593037`
- gated_sharpe_pooled: `0.154446`
- sharpe_all_positive: `False`
- n_fills_gated_per_underlying: `{'BTC': 7, 'ETH': 4}`
- fills_positive: `True`
- fractional_max_drawdown: `0.09515986`
- drawdown_ok: `True`
- paired_permutation_pooled: `{'observed_mean_diff': -3.244e-05, 'p_value': 0.57671164, 'reps': 2000}`
- permutation_ok: `False`
- block_bootstrap_ci_gated_mean_return: `[-0.00021123, 0.00021291]`
- bootstrap_ok: `False`
- bh_fdr_any_reject_alpha_0.1: `False`
- per_underlying_permutation_pvalues: `[0.36331834, 0.69265367]`

EVAL-188 Stage-2 verdict on a strictly-forward fresh capture with the frozen Stage-1 configuration. GO CONFIRMED only if every preregistered GO-bar check passes; BLOCKED (never NO-GO) when floor, disjointness, or power fails.

# EVAL_189_TOX_FILTERED_SURFACE_COMBINED - EVAL-189 Stage-2 verdict

- Generated: `2026-12-14T17:57:42Z`
- Task: `EVAL189-TOX-FILTERED-SURFACE-TAKER`
- Verdict: `NO-GO CONFIRMED (PASS)`
- Captures: `2`

## GO-bar checks

- underlyings_present: `True`
- floor_ok: `True`
- forward_disjoint_ok: `True`
- power_ok: `True`
- pooled_eval_bars: `1000`
- min_pooled_eval_bars: `790`
- filtered_sharpe_btc: `2.023368`
- filtered_sharpe_eth: `-5.706104`
- filtered_sharpe_pooled: `-1.841368`
- sharpe_all_positive: `False`
- n_fills_filtered_per_underlying: `{'BTC': 260, 'ETH': 220}`
- fills_positive: `True`
- fractional_max_drawdown: `0.04830465`
- drawdown_ok: `True`
- paired_permutation_pooled: `{'observed_mean_diff': 2.014e-05, 'p_value': 0.28535732, 'reps': 2000}`
- permutation_ok: `False`
- block_bootstrap_ci_filtered_mean_return: `[-9.822e-05, 8.432e-05]`
- bootstrap_ok: `False`
- bh_fdr_any_reject_alpha_0.1: `False`
- per_underlying_permutation_pvalues: `[0.07296352, 0.65517241]`

EVAL-189 Stage-2 verdict on a strictly-forward fresh capture with the frozen Stage-1 configuration. GO CONFIRMED only if every preregistered GO-bar check passes; BLOCKED (never NO-GO) when floor, disjointness, or power fails.

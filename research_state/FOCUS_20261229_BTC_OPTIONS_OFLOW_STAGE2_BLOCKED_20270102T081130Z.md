# FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE2_COMBINED — FOCUS-20261229 BTC options order-flow Stage-2 (combined)

- Generated: `2027-01-02T08:11:30Z`
- Task: `FOCUS20261229-BTC-OF-ORDER-FLOW-STAGE2`
- Preregistration: `FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE1` (20261229T032407Z)
- Verdict rung: `True`
- Verdict: **BLOCKED**
- Terminal: `False`
- Forward floor start: `2026-12-14T17:57:42Z`
- Earliest trailing-window end: `2027-01-02T03:24:07Z`

## Captures

| capture | window | n_bars | n_test | primary n | primary p | primary IC | primary CI | verdict |
|---|---|---|---|---|---|---|---|---|

## Frozen config

```json
{
  "features": [
    "ofi",
    "toxicity_z",
    "trade_size_sign",
    "cross_venue_basis"
  ],
  "labels": [
    "fwd_300s_atm_iv_change",
    "fwd_900s_rv_change",
    "fwd_900s_hedging_demand_proxy"
  ],
  "bar_seconds": 300.0,
  "eval_half": 0.5,
  "zwindow": 20,
  "permutation_seed": 20261126,
  "permutation_reps": 2000,
  "bootstrap_reps": 2000,
  "bootstrap_block": 5,
  "min_evaluation_bars": 200,
  "purge_embargo_seconds": 900.0,
  "train_valid_test_fractions": [
    0.5,
    0.25,
    0.25
  ],
  "purge_bars": 3
}
```

This is a frozen predictive verdict. Never treat BLOCKED/underpowered as NO-GO; never tune frozen config/thresholds; never re-run/re-litigate/re-seal sealed EVAL-02..190 or src/.

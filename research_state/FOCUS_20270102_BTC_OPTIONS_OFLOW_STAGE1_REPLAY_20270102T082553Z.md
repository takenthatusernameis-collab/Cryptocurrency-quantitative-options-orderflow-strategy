# FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE1_REPLAY — FOCUS-20270102 BTC options order-flow Stage-1 replay (no verdict)

- Generated: `2027-01-02T08:25:53Z`
- Task: `FOCUS20270102-BTC-OF-ORDER-FLOW-STAGE1`
- Preregistration: `FOCUS_20270102_BTC_OPTIONS_OFLOW_STAGE1` (20270102T082500Z)
- Verdict rung: `False`
- Sealed captures: 2
- Powered captures (>= 200 test bars): 2

## Frozen config

- features: `['ofi', 'toxicity_z', 'trade_size_sign', 'cross_venue_basis']`
- labels: `['fwd_300s_atm_iv_change', 'fwd_900s_rv_change', 'fwd_900s_hedging_demand_proxy']`
- bar: 300.0s; zwindow: 20; purge/embargo: 900.0s
- permutation: 2000 reps seed 20261126; bootstrap: 2000 reps block 5

## Primary endpoint (OFI -> fwd 300s ATM IV change) by capture

| capture | window | n_bars | n_test | n paired | IC | one-sided p | bootstrap 95% CI | powered |
|---|---|---|---|---|---|---|---|---|
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | 2026-11-16T07:36:28Z → 2026-11-20T00:24:28Z | 1001 | 248 | 226 | -0.055079 | 0.824088 | [-0.181103, 0.075796] | True |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | 2026-11-16T08:04:50Z → 2026-11-20T00:52:50Z | 1001 | 248 | 225 | 0.011546 | 0.371814 | [-0.137140, 0.145318] | True |

Pooled primary median IC: `-0.021766682391646124`

## Pooled endpoint medians (captures with >= 3 paired bars)

| feature::label | median IC | captures |
|---|---|---|
| `cross_venue_basis::fwd_300s_atm_iv_change` | 0.03539942178581565 | 2 |
| `cross_venue_basis::fwd_900s_hedging_demand_proxy` | 0.0929970868795339 | 2 |
| `cross_venue_basis::fwd_900s_rv_change` | -0.018653354984536796 | 2 |
| `ofi::fwd_300s_atm_iv_change` | -0.021766682391646124 | 2 |
| `ofi::fwd_900s_hedging_demand_proxy` | -0.11962847514055602 | 2 |
| `ofi::fwd_900s_rv_change` | 0.03707782193245151 | 2 |
| `toxicity_z::fwd_300s_atm_iv_change` | 0.06806072834699861 | 2 |
| `toxicity_z::fwd_900s_hedging_demand_proxy` | 0.05792295326767252 | 2 |
| `toxicity_z::fwd_900s_rv_change` | 9.710401553664249e-05 | 2 |
| `trade_size_sign::fwd_300s_atm_iv_change` | -0.028731125692440122 | 2 |
| `trade_size_sign::fwd_900s_hedging_demand_proxy` | -0.08434054949448792 | 2 |
| `trade_size_sign::fwd_900s_rv_change` | -0.019847571175611388 | 2 |

## Notes

- Stage-1 diagnostics only. No GO/NO-GO and no verdict is emitted. Stage-2 requires a future frozen-contract gate on a fresh, strictly-forward, disjoint real BTC three-way capture; this replay refuses every directory outside the sealed-fixture allowlist.
- Errors: none

This artifact is a non-verdict Stage-1 replay. It never emits GO/NO-GO and never reads a Stage-2 capture.

# FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE1_REPLAY — FOCUS-20261229 BTC options order-flow Stage-1 replay (no verdict)

- Generated: `2026-12-29T03:59:49Z`
- Task: `FOCUS20261229-BTC-OF-ORDER-FLOW-STAGE1`
- Preregistration: `FOCUS_20261229_BTC_OPTIONS_OFLOW_STAGE1` (20261229T032407Z)
- Verdict rung: `False`
- Sealed captures: 4
- Powered captures (>= 200 test bars): 4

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
| data/raw/eval190cap/three_way_BTC_20261229T003342Z.json | 2026-12-25T07:45:41Z → 2026-12-29T00:33:41Z | 1001 | 248 | 225 | 0.026029 | 0.350325 | [-0.096177, 0.173529] | True |
| data/raw/eval190cap2/three_way_BTC_20261229T013017Z.json | 2026-12-25T08:42:17Z → 2026-12-29T01:30:17Z | 1001 | 248 | 225 | 0.020665 | 0.353823 | [-0.108216, 0.172348] | True |

Pooled primary median IC: `0.016105156618177022`

## Pooled endpoint medians (captures with >= 3 paired bars)

| feature::label | median IC | captures |
|---|---|---|
| `cross_venue_basis::fwd_300s_atm_iv_change` | 0.04271962239503689 | 4 |
| `cross_venue_basis::fwd_900s_hedging_demand_proxy` | 0.09250534768886087 | 4 |
| `cross_venue_basis::fwd_900s_rv_change` | -0.031062268969963034 | 4 |
| `ofi::fwd_300s_atm_iv_change` | 0.016105156618177022 | 4 |
| `ofi::fwd_900s_hedging_demand_proxy` | -0.12056178742590795 | 4 |
| `ofi::fwd_900s_rv_change` | -0.020577483292397326 | 4 |
| `toxicity_z::fwd_300s_atm_iv_change` | 0.10486682759659575 | 4 |
| `toxicity_z::fwd_900s_hedging_demand_proxy` | -0.01597402740540768 | 4 |
| `toxicity_z::fwd_900s_rv_change` | -0.015914042546246808 | 4 |
| `trade_size_sign::fwd_300s_atm_iv_change` | -0.05184059639636111 | 4 |
| `trade_size_sign::fwd_900s_hedging_demand_proxy` | -0.08434054949448792 | 4 |
| `trade_size_sign::fwd_900s_rv_change` | -0.006589609054337449 | 4 |

## Notes

- Stage-1 diagnostics only. No GO/NO-GO and no verdict is emitted. Stage-2 requires a future frozen-contract gate on a fresh, strictly-forward, disjoint real BTC three-way capture; this replay refuses every directory outside the sealed-fixture allowlist.
- Errors: none

This artifact is a non-verdict Stage-1 replay. It never emits GO/NO-GO and never reads a Stage-2 capture.

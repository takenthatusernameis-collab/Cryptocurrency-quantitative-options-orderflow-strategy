# EVAL_189_TOX_FILTERED_SURFACE_STAGE1 - EVAL-189 Stage-1 discovery replay (no verdict)

- Generated: `2026-12-10T12:22:16Z`
- Task: `EVAL189-TOX-FILTERED-SURFACE-TAKER`
- Captures: `12`, underlyings: `['BTC', 'ETH']`
- Verdict rung: `False`

## Frozen Stage-2 configuration

| key | value |
|---|---|
| surface_signal | skew |
| bar_seconds | 300.0 |
| z_gate | 1.5 |
| z_kill | 3.0 |
| hedge_fee_bps | 5.0 |
| eval_half | 0.5 |
| zwindow | 20 |
| min_pooled_eval_bars | 790 |

## Per capture x underlying

| capture | underlying | floor_ok | arm | n_fills | net_sharpe | max_drawdown |
|---|---|---|---|---|---|---|
| data/raw/eval188cap/three_way_BTC_20261210T084300Z.json | BTC | True | unconditional | 288 | -28.006273 | 0.10370817 |
| data/raw/eval188cap/three_way_BTC_20261210T084300Z.json | BTC | True | filtered | 258 | -23.89146 | 0.08487143 |
| data/raw/eval188cap/three_way_ETH_20261210T084300Z.json | ETH | False | unconditional | 281 | -0.959809 | 0.07444833 |
| data/raw/eval188cap/three_way_ETH_20261210T084300Z.json | ETH | False | filtered | 249 | -16.867863 | 0.06234462 |
| data/raw/eval188cap2/three_way_BTC_20261210T105714Z.json | BTC | True | unconditional | 286 | -28.116597 | 0.09603038 |
| data/raw/eval188cap2/three_way_BTC_20261210T105714Z.json | BTC | True | filtered | 253 | -20.042556 | 0.07878186 |
| data/raw/eval188cap2/three_way_ETH_20261210T105714Z.json | ETH | True | unconditional | 275 | -13.983221 | 0.11905496 |
| data/raw/eval188cap2/three_way_ETH_20261210T105714Z.json | ETH | True | filtered | 240 | -16.283663 | 0.07906341 |
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | BTC | False | unconditional | 144 | -27.147508 | 0.01367364 |
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | BTC | False | filtered | 138 | -14.956164 | 0.00831325 |
| data/raw/eval60/three_way_ETH_20261116T001342Z.json | ETH | False | unconditional | 144 | -30.7307 | 0.03265779 |
| data/raw/eval60/three_way_ETH_20261116T001342Z.json | ETH | False | filtered | 144 | -30.7307 | 0.03265779 |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | BTC | False | unconditional | 144 | -37.957823 | 0.01139645 |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | BTC | False | filtered | 134 | 2.646759 | 0.00345295 |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | BTC | False | unconditional | 144 | -49.925389 | 0.01968693 |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | BTC | False | filtered | 139 | -31.181529 | 0.01261974 |
| data/raw/eval61/three_way_ETH_20261116T022541Z.json | ETH | False | unconditional | 144 | -14.226578 | 0.03984996 |
| data/raw/eval61/three_way_ETH_20261116T022541Z.json | ETH | False | filtered | 144 | -14.226578 | 0.03984996 |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | BTC | False | unconditional | 286 | -16.170394 | 0.035894 |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | BTC | False | filtered | 262 | -1.044747 | 0.02034754 |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | BTC | False | unconditional | 288 | -22.169158 | 0.03942674 |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | BTC | False | filtered | 271 | -12.409651 | 0.02470025 |
| data/raw/eval68/three_way_ETH_20261120T005250Z.json | ETH | False | unconditional | 280 | -17.547157 | 0.07990646 |
| data/raw/eval68/three_way_ETH_20261120T005250Z.json | ETH | False | filtered | 252 | -15.737861 | 0.07785032 |

## Pooled

- Mean unconditional Sharpe: `-23.911717`
- Mean filtered Sharpe: `-16.227168`

EVAL-189 Stage-1 discovery replay. Emits no GO/NO-GO verdict. Single frozen config (skew, 300s); toxicity thresholds are sealed EVAL-67 constants, never tuned on evaluation bars.

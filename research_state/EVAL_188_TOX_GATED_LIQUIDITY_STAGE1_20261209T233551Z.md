# EVAL_188_TOX_GATED_LIQUIDITY_STAGE1 - EVAL-188 Stage-1 discovery replay (no verdict)

- Generated: `2026-12-09T23:35:51Z`
- Task: `EVAL188-TOX-GATED-LIQUIDITY-REPLAY`
- Captures: `8`, underlyings: `['BTC', 'ETH']`
- Verdict rung: `False`

## Frozen Stage-2 configuration (calibration-half evidence only)

| key | value |
|---|---|
| z_gate | 1.5 |
| z_kill | 3.0 |
| quote_size | 1.0 |
| max_inventory | 2.0 |
| hedge_fee_bps | 5.0 |
| maker_fee_bps | 0.0 |
| markout_horizons_s | [60, 300] |

## Per capture x underlying

| capture | underlying | floor_ok | arm | n_fills | net_sharpe | mdd_usd | markout_300_bps |
|---|---|---|---|---|---|---|---|
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | BTC | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | BTC | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | BTC | False | taker_baseline | 285 | -60.604552 | 2218.366789 | 0.0 |
| data/raw/eval60/three_way_ETH_20261116T001342Z.json | ETH | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval60/three_way_ETH_20261116T001342Z.json | ETH | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval60/three_way_ETH_20261116T001342Z.json | ETH | False | taker_baseline | 285 | -59.545365 | 181.854213 | 0.0 |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | BTC | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | BTC | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | BTC | False | taker_baseline | 285 | -43.289751 | 2415.034417 | 0.0 |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | BTC | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | BTC | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | BTC | False | taker_baseline | 285 | -76.985261 | 3522.133763 | 0.0 |
| data/raw/eval61/three_way_ETH_20261116T022541Z.json | ETH | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval61/three_way_ETH_20261116T022541Z.json | ETH | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval61/three_way_ETH_20261116T022541Z.json | ETH | False | taker_baseline | 285 | -35.44529 | 182.072582 | 0.0 |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | BTC | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | BTC | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | BTC | False | taker_baseline | 288 | -31.230391 | 4292.296058 | 0.0 |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | BTC | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | BTC | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | BTC | False | taker_baseline | 289 | -23.31733 | 3677.883262 | 0.0 |
| data/raw/eval68/three_way_ETH_20261120T005250Z.json | ETH | False | ungated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval68/three_way_ETH_20261120T005250Z.json | ETH | False | gated | 0 | 0.0 | 0.0 | 0.0 |
| data/raw/eval68/three_way_ETH_20261120T005250Z.json | ETH | False | taker_baseline | 281 | -27.249123 | 237.684746 | 0.0 |

## Pooled

- Mean ungated Sharpe: `0.0`
- Mean gated Sharpe: `0.0`

EVAL-188 Stage-1 discovery replay. Emits no GO/NO-GO verdict. Freezes the Stage-2 configuration (gate thresholds, caps, fee schedule, quote size) from calibration-half evidence only; thresholds derive from the sealed EVAL-67 expanding-z toxicity definition and are never tuned on evaluation bars.

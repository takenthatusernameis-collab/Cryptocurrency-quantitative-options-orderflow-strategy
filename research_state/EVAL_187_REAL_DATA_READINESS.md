# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-29T03:20:48Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **ATTENTION**
- Captures scanned: `12`
- Bytes scanned: `1068518010`
- Records scanned: `4093666`
- Surface snapshots: `7844`
- Option trades: `39098`
- Perp candles: `37211`
- OKX perp trades: `4009513`

## Status counts

| status | count |
|---|---:|
| OK | 11 |
| SPARSE | 0 |
| DEGENERATE | 1 |
| ERROR | 0 |

## Issue counts

| issue | count |
|---|---:|
| okx_perp_trades_empty | 1 |
| option_trades_empty | 1 |
| perp_candles_empty | 1 |
| surface_snapshots_empty | 1 |

## Captures

| relative path | underlying | status | span s | snaps | quotes | opt trades | perp candles | okx trades | issues |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| data/raw/eval190cap/three_way_BTC_20261229T003342Z.json | BTC | OK | 319680.0 | 1066 | 233700 | 3947 | 5001 | 511322 |  |
| data/raw/eval190cap/three_way_ETH_20261229T003342Z.json | ETH | OK | 319680.0 | 1066 | 216518 | 1869 | 5001 | 301928 |  |
| data/raw/eval190cap2/three_way_BTC_20261229T013017Z.json | BTC | OK | 319680.0 | 1067 | 234958 | 3940 | 5001 | 115845 |  |
| data/raw/eval190cap2/three_way_ETH_20261229T013017Z.json | ETH | DEGENERATE | 319680.0 | 0 | 0 | 0 | 0 | 0 | surface_snapshots_empty, option_trades_empty, perp_candles_empty, okx_perp_trades_empty |
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | BTC | OK | 86400.0 | 289 | 28711 | 3068 | 1441 | 356839 |  |
| data/raw/eval60/three_way_ETH_20261116T001342Z.json | ETH | OK | 86400.0 | 289 | 75179 | 4289 | 1441 | 231050 |  |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | BTC | OK | 86400.0 | 289 | 74998 | 6872 | 1441 | 337531 |  |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | BTC | OK | 86400.0 | 289 | 25125 | 2748 | 1441 | 319777 |  |
| data/raw/eval61/three_way_ETH_20261116T022541Z.json | ETH | OK | 86400.0 | 289 | 76735 | 3558 | 1441 | 176925 |  |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | BTC | OK | 319680.0 | 1066 | 71328 | 3443 | 5001 | 543520 |  |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | BTC | OK | 319680.0 | 1067 | 69626 | 3469 | 5001 | 543522 |  |
| data/raw/eval68/three_way_ETH_20261120T005250Z.json | ETH | OK | 319680.0 | 1067 | 78156 | 1895 | 5001 | 571254 |  |

## Forward capture

- Directory: `/home/runner/work/Cryptocurrency-quantitative-options-orderflow-strategy/Cryptocurrency-quantitative-options-orderflow-strategy/data/raw/eval185cap`
- File count: `0`
- All OK: `False`
- Statuses: ``

Run `python3 scripts/eval186_forward_data_preflight.py` for the authoritative EVAL-186 forward-data verdict.

# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-24T09:42:12Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `16`
- Bytes scanned: `2091266926`
- Records scanned: `7067739`
- Surface snapshots: `13175`
- Option trades: `51625`
- Perp candles: `62216`
- OKX perp trades: `6940723`

## Status counts

| status | count |
|---|---:|
| OK | 16 |
| SPARSE | 0 |
| DEGENERATE | 0 |
| ERROR | 0 |

## Issue counts

| issue | count |
|---|---:|
| none | 0 |

## Captures

| relative path | underlying | status | span s | snaps | quotes | opt trades | perp candles | okx trades | issues |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| data/raw/eval190cap/three_way_BTC_20261224T045315Z.json | BTC | OK | 319680.0 | 1066 | 259770 | 3491 | 5001 | 540716 |  |
| data/raw/eval190cap/three_way_ETH_20261224T045315Z.json | ETH | OK | 319680.0 | 1066 | 250195 | 1875 | 5001 | 429404 |  |
| data/raw/eval190cap2/three_way_BTC_20261224T060349Z.json | BTC | OK | 319680.0 | 1066 | 261072 | 3654 | 5001 | 547799 |  |
| data/raw/eval190cap2/three_way_ETH_20261224T060349Z.json | ETH | OK | 319680.0 | 1066 | 249478 | 1913 | 5001 | 427291 |  |
| data/raw/eval190cap3/three_way_BTC_20261224T071221Z.json | BTC | OK | 319680.0 | 1067 | 262549 | 3653 | 5001 | 547408 |  |
| data/raw/eval190cap3/three_way_ETH_20261224T071221Z.json | ETH | OK | 319680.0 | 1067 | 250937 | 1894 | 5001 | 411415 |  |
| data/raw/eval190cap4/three_way_BTC_20261224T081918Z.json | BTC | OK | 319680.0 | 1066 | 263466 | 3787 | 5001 | 548866 |  |
| data/raw/eval190cap4/three_way_ETH_20261224T081918Z.json | ETH | OK | 319680.0 | 1066 | 217874 | 2016 | 5001 | 407406 |  |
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

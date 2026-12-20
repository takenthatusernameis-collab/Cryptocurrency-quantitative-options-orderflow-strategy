# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-20T08:43:53Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `17`
- Bytes scanned: `2426076571`
- Records scanned: `7720166`
- Surface snapshots: `14246`
- Option trades: `49931`
- Perp candles: `67217`
- OKX perp trades: `7588772`

## Status counts

| status | count |
|---|---:|
| OK | 17 |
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
| data/raw/eval190cap/three_way_BTC_20261220T035300Z.json | BTC | OK | 319680.0 | 1066 | 278453 | 2778 | 5001 | 504994 |  |
| data/raw/eval190cap/three_way_ETH_20261220T035300Z.json | ETH | OK | 319680.0 | 1066 | 273671 | 1858 | 5001 | 495781 |  |
| data/raw/eval190cap2/three_way_BTC_20261220T045235Z.json | BTC | OK | 319680.0 | 1067 | 280169 | 2729 | 5001 | 504762 |  |
| data/raw/eval190cap2/three_way_ETH_20261220T045235Z.json | ETH | OK | 319680.0 | 1067 | 275992 | 1834 | 5001 | 494828 |  |
| data/raw/eval190cap3/three_way_BTC_20261220T055111Z.json | BTC | OK | 319680.0 | 1067 | 281717 | 2689 | 5001 | 506140 |  |
| data/raw/eval190cap3/three_way_ETH_20261220T055111Z.json | ETH | OK | 319680.0 | 1067 | 278136 | 1755 | 5001 | 494824 |  |
| data/raw/eval190cap4/three_way_BTC_20261220T065125Z.json | BTC | OK | 319680.0 | 1067 | 283265 | 2671 | 5001 | 506120 |  |
| data/raw/eval190cap4/three_way_ETH_20261220T065125Z.json | ETH | OK | 319680.0 | 1067 | 280270 | 1722 | 5001 | 494888 |  |
| data/raw/eval190cap5/three_way_BTC_20261220T075101Z.json | BTC | OK | 319680.0 | 1067 | 284801 | 2553 | 5001 | 506017 |  |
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

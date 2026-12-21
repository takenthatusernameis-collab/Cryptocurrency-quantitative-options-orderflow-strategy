# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-21T09:02:15Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `18`
- Bytes scanned: `2651157630`
- Records scanned: `8235594`
- Surface snapshots: `15311`
- Option trades: `57439`
- Perp candles: `72218`
- OKX perp trades: `8090626`

## Status counts

| status | count |
|---|---:|
| OK | 18 |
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
| data/raw/eval190cap/three_way_BTC_20261221T035623Z.json | BTC | OK | 319680.0 | 1067 | 278550 | 3426 | 5001 | 523532 |  |
| data/raw/eval190cap/three_way_ETH_20261221T035623Z.json | ETH | OK | 319680.0 | 1067 | 283259 | 1805 | 5001 | 486975 |  |
| data/raw/eval190cap2/three_way_BTC_20261221T045451Z.json | BTC | OK | 319680.0 | 1066 | 279449 | 3663 | 5001 | 523072 |  |
| data/raw/eval190cap2/three_way_ETH_20261221T045451Z.json | ETH | OK | 319680.0 | 1066 | 284786 | 1824 | 5001 | 482912 |  |
| data/raw/eval190cap3/three_way_BTC_20261221T055358Z.json | BTC | OK | 319680.0 | 1066 | 280671 | 3763 | 5001 | 523145 |  |
| data/raw/eval190cap3/three_way_ETH_20261221T055358Z.json | ETH | OK | 319680.0 | 1066 | 286606 | 1888 | 5001 | 480652 |  |
| data/raw/eval190cap4/three_way_BTC_20261221T065228Z.json | BTC | OK | 319680.0 | 1067 | 282081 | 3876 | 5001 | 524867 |  |
| data/raw/eval190cap4/three_way_ETH_20261221T065228Z.json | ETH | OK | 319680.0 | 1067 | 288589 | 1925 | 5001 | 478946 |  |
| data/raw/eval190cap5/three_way_BTC_20261221T075148Z.json | BTC | OK | 319680.0 | 1067 | 283224 | 4014 | 5001 | 525808 |  |
| data/raw/eval190cap5/three_way_ETH_20261221T075148Z.json | ETH | OK | 319680.0 | 1067 | 290369 | 1913 | 5001 | 460299 |  |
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

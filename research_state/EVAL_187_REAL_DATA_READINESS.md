# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-27T15:13:08Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `20`
- Bytes scanned: `2501878744`
- Records scanned: `8475833`
- Surface snapshots: `17445`
- Option trades: `45604`
- Perp candles: `82220`
- OKX perp trades: `8330564`

## Status counts

| status | count |
|---|---:|
| OK | 20 |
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
| data/raw/eval190cap/three_way_BTC_20261227T095639Z.json | BTC | OK | 319680.0 | 1067 | 217084 | 1728 | 5001 | 536803 |  |
| data/raw/eval190cap/three_way_ETH_20261227T095639Z.json | ETH | OK | 319680.0 | 1067 | 195430 | 835 | 5001 | 337218 |  |
| data/raw/eval190cap2/three_way_BTC_20261227T104705Z.json | BTC | OK | 319680.0 | 1067 | 218325 | 1712 | 5001 | 536790 |  |
| data/raw/eval190cap2/three_way_ETH_20261227T104705Z.json | ETH | OK | 319680.0 | 1067 | 196624 | 841 | 5001 | 335672 |  |
| data/raw/eval190cap3/three_way_BTC_20261227T113731Z.json | BTC | OK | 319680.0 | 1067 | 219587 | 1765 | 5001 | 536723 |  |
| data/raw/eval190cap3/three_way_ETH_20261227T113731Z.json | ETH | OK | 319680.0 | 1067 | 197850 | 882 | 5001 | 335625 |  |
| data/raw/eval190cap4/three_way_BTC_20261227T122820Z.json | BTC | OK | 319680.0 | 1066 | 220720 | 1873 | 5001 | 535881 |  |
| data/raw/eval190cap4/three_way_ETH_20261227T122820Z.json | ETH | OK | 319680.0 | 1066 | 198979 | 920 | 5001 | 338073 |  |
| data/raw/eval190cap5/three_way_BTC_20261227T132104Z.json | BTC | OK | 319680.0 | 1067 | 222258 | 1848 | 5001 | 536200 |  |
| data/raw/eval190cap5/three_way_ETH_20261227T132104Z.json | ETH | OK | 319680.0 | 1067 | 200472 | 916 | 5001 | 338143 |  |
| data/raw/eval190cap6/three_way_BTC_20261227T141333Z.json | BTC | OK | 319680.0 | 1066 | 223376 | 1984 | 5001 | 535952 |  |
| data/raw/eval190cap6/three_way_ETH_20261227T141333Z.json | ETH | OK | 319680.0 | 1066 | 201613 | 958 | 5001 | 347066 |  |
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

# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-28T15:04:51Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `20`
- Bytes scanned: `2497410835`
- Records scanned: `8332136`
- Surface snapshots: `17449`
- Option trades: `64990`
- Perp candles: `82220`
- OKX perp trades: `8167477`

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
| data/raw/eval190cap/three_way_BTC_20261228T095731Z.json | BTC | OK | 319680.0 | 1067 | 218291 | 4232 | 5001 | 541337 |  |
| data/raw/eval190cap/three_way_ETH_20261228T095731Z.json | ETH | OK | 319680.0 | 1067 | 198318 | 1699 | 5001 | 322956 |  |
| data/raw/eval190cap2/three_way_BTC_20261228T104750Z.json | BTC | OK | 319680.0 | 1067 | 219250 | 4288 | 5001 | 541379 |  |
| data/raw/eval190cap2/three_way_ETH_20261228T104750Z.json | ETH | OK | 319680.0 | 1067 | 199359 | 1735 | 5001 | 317803 |  |
| data/raw/eval190cap3/three_way_BTC_20261228T113744Z.json | BTC | OK | 319680.0 | 1067 | 220197 | 4205 | 5001 | 541397 |  |
| data/raw/eval190cap3/three_way_ETH_20261228T113744Z.json | ETH | OK | 319680.0 | 1067 | 200409 | 1727 | 5001 | 305128 |  |
| data/raw/eval190cap4/three_way_BTC_20261228T122659Z.json | BTC | OK | 319680.0 | 1067 | 221133 | 4129 | 5001 | 541345 |  |
| data/raw/eval190cap4/three_way_ETH_20261228T122659Z.json | ETH | OK | 319680.0 | 1067 | 201459 | 1763 | 5001 | 300526 |  |
| data/raw/eval190cap5/three_way_BTC_20261228T131600Z.json | BTC | OK | 319680.0 | 1067 | 222060 | 4150 | 5001 | 541411 |  |
| data/raw/eval190cap5/three_way_ETH_20261228T131600Z.json | ETH | OK | 319680.0 | 1067 | 202506 | 1730 | 5001 | 294576 |  |
| data/raw/eval190cap6/three_way_BTC_20261228T140511Z.json | BTC | OK | 319680.0 | 1067 | 223023 | 4218 | 5001 | 540959 |  |
| data/raw/eval190cap6/three_way_ETH_20261228T140511Z.json | ETH | OK | 319680.0 | 1067 | 203553 | 1772 | 5001 | 298242 |  |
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

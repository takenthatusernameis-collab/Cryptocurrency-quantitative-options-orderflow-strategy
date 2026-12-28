# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-28T07:26:16Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `14`
- Bytes scanned: `1633893963`
- Records scanned: `5825655`
- Surface snapshots: `11047`
- Option trades: `43650`
- Perp candles: `52214`
- OKX perp trades: `5718744`

## Status counts

| status | count |
|---|---:|
| OK | 14 |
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
| data/raw/eval190cap/three_way_BTC_20261228T041126Z.json | BTC | OK | 319680.0 | 1067 | 243297 | 3355 | 5001 | 535379 |  |
| data/raw/eval190cap/three_way_ETH_20261228T041126Z.json | ETH | OK | 319680.0 | 1067 | 222059 | 1322 | 5001 | 341538 |  |
| data/raw/eval190cap2/three_way_BTC_20261228T051116Z.json | BTC | OK | 319680.0 | 1067 | 244635 | 3411 | 5001 | 539631 |  |
| data/raw/eval190cap2/three_way_ETH_20261228T051116Z.json | ETH | OK | 319680.0 | 1067 | 223391 | 1343 | 5001 | 340618 |  |
| data/raw/eval190cap3/three_way_BTC_20261228T061143Z.json | BTC | OK | 319680.0 | 1067 | 245930 | 3453 | 5001 | 543256 |  |
| data/raw/eval190cap3/three_way_ETH_20261228T061143Z.json | ETH | OK | 319680.0 | 1067 | 224709 | 1424 | 5001 | 337904 |  |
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

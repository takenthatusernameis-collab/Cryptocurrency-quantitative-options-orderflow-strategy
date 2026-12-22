# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-22T09:26:24Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `19`
- Bytes scanned: `2780283271`
- Records scanned: `8650092`
- Surface snapshots: `16378`
- Option trades: `81666`
- Perp candles: `77219`
- OKX perp trades: `8474829`

## Status counts

| status | count |
|---|---:|
| OK | 19 |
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
| data/raw/eval190cap/three_way_BTC_20261222T040209Z.json | BTC | OK | 319680.0 | 1067 | 271402 | 6499 | 5001 | 530514 |  |
| data/raw/eval190cap/three_way_ETH_20261222T040209Z.json | ETH | OK | 319680.0 | 1067 | 274434 | 2487 | 5001 | 435488 |  |
| data/raw/eval190cap2/three_way_BTC_20261222T050028Z.json | BTC | OK | 319680.0 | 1067 | 272289 | 6506 | 5001 | 530365 |  |
| data/raw/eval190cap2/three_way_ETH_20261222T050028Z.json | ETH | OK | 319680.0 | 1067 | 275787 | 2486 | 5001 | 437272 |  |
| data/raw/eval190cap3/three_way_BTC_20261222T055809Z.json | BTC | OK | 319680.0 | 1066 | 272869 | 6646 | 5001 | 528616 |  |
| data/raw/eval190cap3/three_way_ETH_20261222T055809Z.json | ETH | OK | 319680.0 | 1066 | 276820 | 2529 | 5001 | 450856 |  |
| data/raw/eval190cap4/three_way_BTC_20261222T065557Z.json | BTC | OK | 319680.0 | 1067 | 273937 | 6706 | 5001 | 528580 |  |
| data/raw/eval190cap4/three_way_ETH_20261222T065557Z.json | ETH | OK | 319680.0 | 1067 | 278346 | 2558 | 5001 | 454768 |  |
| data/raw/eval190cap5/three_way_BTC_20261222T075411Z.json | BTC | OK | 319680.0 | 1066 | 274479 | 6689 | 5001 | 528629 |  |
| data/raw/eval190cap5/three_way_ETH_20261222T075411Z.json | ETH | OK | 319680.0 | 1066 | 279372 | 2499 | 5001 | 440684 |  |
| data/raw/eval190cap6/three_way_BTC_20261222T085228Z.json | BTC | OK | 319680.0 | 1067 | 244382 | 6719 | 5001 | 528639 |  |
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

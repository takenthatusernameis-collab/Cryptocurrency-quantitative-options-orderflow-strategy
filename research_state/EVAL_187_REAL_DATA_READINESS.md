# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-20T15:18:06Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `18`
- Bytes scanned: `2468025575`
- Records scanned: `8063732`
- Surface snapshots: `15311`
- Option trades: `48467`
- Perp candles: `72218`
- OKX perp trades: `7927736`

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
| data/raw/eval190cap/three_way_BTC_20261220T094440Z.json | BTC | OK | 319680.0 | 1066 | 252274 | 2449 | 5001 | 509020 |  |
| data/raw/eval190cap/three_way_ETH_20261220T094440Z.json | ETH | OK | 319680.0 | 1066 | 246197 | 1529 | 5001 | 465979 |  |
| data/raw/eval190cap2/three_way_BTC_20261220T104624Z.json | BTC | OK | 319680.0 | 1067 | 253970 | 2455 | 5001 | 508894 |  |
| data/raw/eval190cap2/three_way_ETH_20261220T104624Z.json | ETH | OK | 319680.0 | 1067 | 248267 | 1481 | 5001 | 461915 |  |
| data/raw/eval190cap3/three_way_BTC_20261220T114748Z.json | BTC | OK | 319680.0 | 1067 | 255226 | 2259 | 5001 | 508928 |  |
| data/raw/eval190cap3/three_way_ETH_20261220T114748Z.json | ETH | OK | 319680.0 | 1067 | 250127 | 1442 | 5001 | 457780 |  |
| data/raw/eval190cap4/three_way_BTC_20261220T124913Z.json | BTC | OK | 319680.0 | 1066 | 256490 | 2158 | 5001 | 508951 |  |
| data/raw/eval190cap4/three_way_ETH_20261220T124913Z.json | ETH | OK | 319680.0 | 1066 | 251852 | 1370 | 5001 | 455545 |  |
| data/raw/eval190cap5/three_way_BTC_20261220T135033Z.json | BTC | OK | 319680.0 | 1067 | 259256 | 2507 | 5001 | 506386 |  |
| data/raw/eval190cap5/three_way_ETH_20261220T135033Z.json | ETH | OK | 319680.0 | 1067 | 254141 | 1475 | 5001 | 463920 |  |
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

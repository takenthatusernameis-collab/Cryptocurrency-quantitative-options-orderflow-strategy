# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-22T03:13:42Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `16`
- Bytes scanned: `2159596558`
- Records scanned: `7068106`
- Surface snapshots: `13179`
- Option trades: `65980`
- Perp candles: `62216`
- OKX perp trades: `6926731`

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
| data/raw/eval190cap/three_way_BTC_20261221T221211Z.json | BTC | OK | 319680.0 | 1067 | 265331 | 6535 | 5001 | 530257 |  |
| data/raw/eval190cap/three_way_ETH_20261221T221211Z.json | ETH | OK | 319680.0 | 1067 | 266062 | 2528 | 5001 | 429802 |  |
| data/raw/eval190cap2/three_way_BTC_20261221T232055Z.json | BTC | OK | 319680.0 | 1067 | 266645 | 6665 | 5001 | 530357 |  |
| data/raw/eval190cap2/three_way_ETH_20261221T232055Z.json | ETH | OK | 319680.0 | 1067 | 267812 | 2563 | 5001 | 431706 |  |
| data/raw/eval190cap3/three_way_BTC_20261222T002943Z.json | BTC | OK | 319680.0 | 1066 | 267676 | 6689 | 5001 | 530005 |  |
| data/raw/eval190cap3/three_way_ETH_20261222T002943Z.json | ETH | OK | 319680.0 | 1066 | 269251 | 2542 | 5001 | 431894 |  |
| data/raw/eval190cap4/three_way_BTC_20261222T013603Z.json | BTC | OK | 319680.0 | 1067 | 269137 | 6623 | 5001 | 530437 |  |
| data/raw/eval190cap4/three_way_ETH_20261222T013603Z.json | ETH | OK | 319680.0 | 1067 | 271116 | 2493 | 5001 | 431855 |  |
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

# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-23T07:28:15Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `13`
- Bytes scanned: `1570747933`
- Records scanned: `5616365`
- Surface snapshots: `9979`
- Option trades: `59589`
- Perp candles: `47213`
- OKX perp trades: `5499584`

## Status counts

| status | count |
|---|---:|
| OK | 13 |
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
| data/raw/eval190cap/three_way_BTC_20261223T050523Z.json | BTC | OK | 319680.0 | 1067 | 265352 | 8207 | 5001 | 530581 |  |
| data/raw/eval190cap/three_way_ETH_20261223T050523Z.json | ETH | OK | 319680.0 | 1067 | 261242 | 3115 | 5001 | 414116 |  |
| data/raw/eval190cap2/three_way_BTC_20261223T060219Z.json | BTC | OK | 319680.0 | 1067 | 266280 | 7997 | 5001 | 530685 |  |
| data/raw/eval190cap2/three_way_ETH_20261223T060219Z.json | ETH | OK | 319680.0 | 1067 | 262341 | 3054 | 5001 | 413541 |  |
| data/raw/eval190cap3/three_way_BTC_20261223T065916Z.json | BTC | OK | 319680.0 | 1066 | 266988 | 7874 | 5001 | 530243 |  |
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

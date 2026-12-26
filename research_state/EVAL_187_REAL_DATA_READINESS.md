# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-26T15:12:01Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `17`
- Bytes scanned: `2087201247`
- Records scanned: `7575878`
- Surface snapshots: `14244`
- Option trades: `58062`
- Perp candles: `67217`
- OKX perp trades: `7436355`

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
| data/raw/eval190cap/three_way_BTC_20261226T100713Z.json | BTC | OK | 319680.0 | 1067 | 217189 | 5030 | 5001 | 528049 |  |
| data/raw/eval190cap/three_way_ETH_20261226T100713Z.json | ETH | OK | 319680.0 | 1067 | 196848 | 1927 | 5001 | 427726 |  |
| data/raw/eval190cap2/three_way_BTC_20261226T110908Z.json | BTC | OK | 319680.0 | 1066 | 219855 | 4741 | 5001 | 529561 |  |
| data/raw/eval190cap2/three_way_ETH_20261226T110908Z.json | ETH | OK | 319680.0 | 1066 | 198259 | 1810 | 5001 | 429240 |  |
| data/raw/eval190cap3/three_way_BTC_20261226T121119Z.json | BTC | OK | 319680.0 | 1067 | 221861 | 4419 | 5001 | 529575 |  |
| data/raw/eval190cap3/three_way_ETH_20261226T121119Z.json | ETH | OK | 319680.0 | 1067 | 200072 | 1754 | 5001 | 427818 |  |
| data/raw/eval190cap4/three_way_BTC_20261226T131330Z.json | BTC | OK | 319680.0 | 1066 | 223466 | 4013 | 5001 | 529431 |  |
| data/raw/eval190cap4/three_way_ETH_20261226T131330Z.json | ETH | OK | 319680.0 | 1066 | 202588 | 1597 | 5001 | 425014 |  |
| data/raw/eval190cap5/three_way_BTC_20261226T141557Z.json | BTC | OK | 319680.0 | 1067 | 225465 | 3429 | 5001 | 529523 |  |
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

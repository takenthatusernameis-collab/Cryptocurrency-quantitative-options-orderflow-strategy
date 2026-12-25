# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-25T20:57:33Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `17`
- Bytes scanned: `2268088910`
- Records scanned: `7772390`
- Surface snapshots: `14243`
- Option trades: `71656`
- Perp candles: `67217`
- OKX perp trades: `7619274`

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
| data/raw/eval190cap/three_way_BTC_20261225T160324Z.json | BTC | OK | 319680.0 | 1066 | 251807 | 6661 | 5001 | 534026 |  |
| data/raw/eval190cap/three_way_ETH_20261225T160324Z.json | ETH | OK | 319680.0 | 1066 | 229150 | 2785 | 5001 | 467206 |  |
| data/raw/eval190cap2/three_way_BTC_20261225T170651Z.json | BTC | OK | 319680.0 | 1067 | 253854 | 6382 | 5001 | 534191 |  |
| data/raw/eval190cap2/three_way_ETH_20261225T170651Z.json | ETH | OK | 319680.0 | 1067 | 230085 | 2807 | 5001 | 467618 |  |
| data/raw/eval190cap3/three_way_BTC_20261225T180836Z.json | BTC | OK | 319680.0 | 1066 | 255405 | 6215 | 5001 | 534058 |  |
| data/raw/eval190cap3/three_way_ETH_20261225T180836Z.json | ETH | OK | 319680.0 | 1066 | 231634 | 2731 | 5001 | 468039 |  |
| data/raw/eval190cap4/three_way_BTC_20261225T191215Z.json | BTC | OK | 319680.0 | 1067 | 257454 | 6079 | 5001 | 534031 |  |
| data/raw/eval190cap4/three_way_ETH_20261225T191215Z.json | ETH | OK | 319680.0 | 1067 | 234702 | 2709 | 5001 | 465973 |  |
| data/raw/eval190cap5/three_way_BTC_20261225T201420Z.json | BTC | OK | 319680.0 | 1066 | 259005 | 5945 | 5001 | 533714 |  |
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

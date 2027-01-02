# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2027-01-02T12:28:13Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `17`
- Bytes scanned: `2010546487`
- Records scanned: `6966826`
- Surface snapshots: `14245`
- Option trades: `66264`
- Perp candles: `67217`
- OKX perp trades: `6819100`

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
| data/raw/eval190cap/three_way_BTC_20270102T085905Z.json | BTC | OK | 319680.0 | 1066 | 202868 | 4932 | 5001 | 450620 |  |
| data/raw/eval190cap/three_way_ETH_20270102T085905Z.json | ETH | OK | 319680.0 | 1066 | 182582 | 2471 | 5001 | 346573 |  |
| data/raw/eval190cap2/three_way_BTC_20270102T095531Z.json | BTC | OK | 319680.0 | 1067 | 204868 | 4924 | 5001 | 450542 |  |
| data/raw/eval190cap2/three_way_ETH_20270102T095531Z.json | ETH | OK | 319680.0 | 1067 | 184326 | 2492 | 5001 | 345093 |  |
| data/raw/eval190cap3/three_way_BTC_20270102T105138Z.json | BTC | OK | 319680.0 | 1067 | 207666 | 4866 | 5001 | 450597 |  |
| data/raw/eval190cap3/three_way_ETH_20270102T105138Z.json | ETH | OK | 319680.0 | 1067 | 185872 | 2466 | 5001 | 343194 |  |
| data/raw/eval190cap4/three_way_BTC_20270102T114746Z.json | BTC | OK | 319680.0 | 1067 | 209406 | 4868 | 5001 | 450672 |  |
| data/raw/eval190focuscap/three_way_BTC_20270102T070820Z.json | BTC | OK | 319680.0 | 1066 | 251406 | 4956 | 5001 | 450807 |  |
| data/raw/eval190focuscap2/three_way_BTC_20270102T074015Z.json | BTC | OK | 319680.0 | 1067 | 252673 | 4947 | 5001 | 450584 |  |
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

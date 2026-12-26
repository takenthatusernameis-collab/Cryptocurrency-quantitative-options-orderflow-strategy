# EVAL_187_REAL_DATA_READINESS_AUDIT — real-data readiness audit (non-verdict)

- Generated: `2026-12-26T02:58:38Z`
- Task: `EVAL187-REAL-DATA-READINESS-AUDIT`
- Verdict rung: `False`
- Audit status: **PASS**
- Captures scanned: `18`
- Bytes scanned: `2485773594`
- Records scanned: `8121663`
- Surface snapshots: `15313`
- Option trades: `72631`
- Perp candles: `72218`
- OKX perp trades: `7961501`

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
| data/raw/eval190cap/three_way_BTC_20261225T220854Z.json | BTC | OK | 319680.0 | 1066 | 262347 | 6063 | 5001 | 533354 |  |
| data/raw/eval190cap/three_way_ETH_20261225T220854Z.json | ETH | OK | 319680.0 | 1066 | 239538 | 2730 | 5001 | 459618 |  |
| data/raw/eval190cap2/three_way_BTC_20261225T230742Z.json | BTC | OK | 319680.0 | 1067 | 264272 | 5880 | 5001 | 533742 |  |
| data/raw/eval190cap2/three_way_ETH_20261225T230742Z.json | ETH | OK | 319680.0 | 1067 | 241410 | 2802 | 5001 | 446135 |  |
| data/raw/eval190cap3/three_way_BTC_20261226T000519Z.json | BTC | OK | 319680.0 | 1067 | 266012 | 5853 | 5001 | 533803 |  |
| data/raw/eval190cap3/three_way_ETH_20261226T000519Z.json | ETH | OK | 319680.0 | 1067 | 243126 | 2805 | 5001 | 437934 |  |
| data/raw/eval190cap4/three_way_BTC_20261226T010256Z.json | BTC | OK | 319680.0 | 1067 | 267615 | 5825 | 5001 | 533636 |  |
| data/raw/eval190cap4/three_way_ETH_20261226T010256Z.json | ETH | OK | 319680.0 | 1067 | 244693 | 2793 | 5001 | 436835 |  |
| data/raw/eval190cap5/three_way_BTC_20261226T020029Z.json | BTC | OK | 319680.0 | 1067 | 269274 | 5753 | 5001 | 533767 |  |
| data/raw/eval190cap5/three_way_ETH_20261226T020029Z.json | ETH | OK | 319680.0 | 1067 | 246348 | 2785 | 5001 | 432259 |  |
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

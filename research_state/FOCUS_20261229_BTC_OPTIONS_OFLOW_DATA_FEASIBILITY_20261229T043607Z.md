# FOCUS_20261229_BTC_OPTIONS_OFLOW_DATA_FEASIBILITY — FOCUS-20261229 BTC options order-flow data feasibility (non-verdict)

- Generated: `2026-12-29T04:36:07Z`
- Status: `NO_COMPLIANT_FRESH_WINDOW`
- Latest sealed end: `2026-12-29T01:30:17Z`
- Earliest compliant Stage-2 window: `2026-12-29T01:30:18Z` → `2027-01-01T18:18:18Z`
- BTC captures scanned: 7; compliant fresh windows: 0

## BTC captures

| capture | window | span_s | option trades | perp candles | snapshots | OKX trades | status | primary pairs | coverage | compliant |
|---|---|---|---|---|---|---|---|---|---|---|
| data/raw/eval190cap/three_way_BTC_20261229T003342Z.json | 2026-12-25T07:45:41Z → 2026-12-29T00:33:41Z | 319680.0 | 3947 | 5001 | 1066 | 511322 | OK | 263 | 0.262737 | False |
| data/raw/eval190cap2/three_way_BTC_20261229T013017Z.json | 2026-12-25T08:42:17Z → 2026-12-29T01:30:17Z | 319680.0 | 3940 | 5001 | 1067 | 115845 | OK | 262 | 0.261738 | False |
| data/raw/eval60/three_way_BTC_20261115T232807Z.json | 2026-11-14T23:28:07Z → 2026-11-15T23:28:07Z | 86400.0 | 3068 | 1441 | 289 | 356839 | OK | 235 | 0.813149 | False |
| data/raw/eval61/three_way_BTC_20261116T005923Z.json | 2026-11-15T00:59:23Z → 2026-11-16T00:59:23Z | 86400.0 | 6872 | 1441 | 289 | 337531 | OK | 280 | 0.968858 | False |
| data/raw/eval61/three_way_BTC_20261116T011441Z.json | 2026-11-15T01:14:41Z → 2026-11-16T01:14:41Z | 86400.0 | 2748 | 1441 | 289 | 319777 | OK | 227 | 0.785467 | False |
| data/raw/eval67/three_way_BTC_20261120T002428Z.json | 2026-11-16T07:36:28Z → 2026-11-20T00:24:28Z | 319680.0 | 3443 | 5001 | 1066 | 543520 | OK | 264 | 0.263736 | False |
| data/raw/eval68/three_way_BTC_20261120T005250Z.json | 2026-11-16T08:04:50Z → 2026-11-20T00:52:50Z | 319680.0 | 3469 | 5001 | 1067 | 543522 | OK | 263 | 0.262737 | False |

Note: Non-verdict data-feasibility audit. It never emits GO/NO-GO and never replaces EVAL-186/190. Stage-2 requires a fresh capture acquired by the frozen gate with exactly one watcher.
Status note: Data-presence only. NO_COMPLIANT_FRESH_WINDOW is not a verdict; it means the sealed BTC pool has no fresh, disjoint, 3.7d, >=200-primary-bar capture.

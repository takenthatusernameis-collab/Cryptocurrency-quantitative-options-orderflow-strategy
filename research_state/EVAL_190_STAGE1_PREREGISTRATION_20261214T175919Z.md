# EVAL_190_STAGE1_PREREGISTRATION — 2026-12-14T17:59:19Z

Built after the EVAL-189 terminal seal
(`EVAL_189_TOX_FILTERED_SURFACE_COMBINED_20261214T175742Z`,
`NO-GO CONFIRMED (PASS)`); `generated_at` inside `[seal_stamp, now]` (B65).
Non-verdict preregistration. Full machine-readable spec:
`EVAL_190_STAGE1_PREREGISTRATION_20261214T175919Z.json`.

Hypothesis (one new traded form, targeting the Stage-0 audit's
`largest_measured_loss_component` =
`residual_inventory_adverse_selection_pnl_e188`): keep the EVAL-188
toxicity-gated maker entry (frozen `z_gate=1.5` / `z_kill=3.0`) but make
residual inventory flat-by-construction — entry only when flat,
inventory-reducing-side-only quotes while held, bar-end perp flatten of
any residual delta at `hedge_fee_bps=5.0`. Control arm is the frozen
EVAL-188 gated replica, never re-tuned. Primary endpoint:
itemized `residual_inventory_pnl_usd` (net − (spread−fees)).

Stage-2 requires a fresh strictly-forward BTC+ETH capture (3.7d,
`--max-per-expiry 60`), window start strictly after
`2026-12-14T17:57:42Z`, disjoint from all sealed windows incl.
EVAL-189cap. GO bar and BLOCKED-power rules are frozen in the JSON.

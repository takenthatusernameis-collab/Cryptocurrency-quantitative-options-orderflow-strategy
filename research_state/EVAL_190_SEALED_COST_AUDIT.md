# EVAL_190_SEALED_COST_AUDIT - EVAL-190 Stage-0 sealed cost audit (non-verdict)

- Generated: `2026-12-11T20:47:31Z`
- Status: `PASS` (ok=True)
- Largest measured loss component: `residual_inventory_adverse_selection_pnl_e188`

## Findings

- taker explicit costs are not the binding term alone: EVAL-185 grid has n_pass=0 at the 0.5x haircut (best pooled Sharpe 0.375719 there) so even halving every traded cost does not rescue any of the 45 configs; best Sharpe still falls as the haircut rises, so costs bite but do not bind alone.
- maker residual inventory/adverse-selection P&L dominates itemized maker economics: gated residual $-4273.843579 vs spread-minus-fees $-35.396085 in EVAL-188, so hedge fees and spread capture are second-order for the maker form
- maker fill starvation confirmed: gated fills 11 vs taker-baseline fills 571 in the same EVAL-188 replay

## Per-eval sealed evidence (informational)

- EVAL69: verdict=`NO-GO CONFIRMED (PASS)` n_sharpes=2 best_sharpe=0.203875 mean_sharpe=0.199263
- EVAL184: verdict=`NO-GO CONFIRMED (PASS)` n_sharpes=12 best_sharpe=0.27264 mean_sharpe=-0.031965
- EVAL185: verdict=`NO-GO CONFIRMED (PASS)` n_sharpes=45 best_sharpe=0.375719 mean_sharpe=-0.013648
- EVAL186: verdict=`NO-GO CONFIRMED (PASS)` n_sharpes=14 best_sharpe=-0.065736 mean_sharpe=-0.393453
- EVAL188: verdict=`NO-GO CONFIRMED (PASS)` n_sharpes=0 best_sharpe=None mean_sharpe=None

## EVAL-185 cost sweep

- cost 0.5x: n=15 n_pass=0 max_sharpe=0.375719 mean_sharpe=0.021513
- cost 1x: n=15 n_pass=0 max_sharpe=0.337613 mean_sharpe=-0.00486
- cost 2x: n=15 n_pass=0 max_sharpe=0.261224 mean_sharpe=-0.057596

## EVAL-188 maker decomposition (USD, summed over captures)

- ungated: fills=27 gross_spread=$99.461926 hedge_fees=$838.036581 net=$-7785.644148 residual=$-7047.069493
- gated: fills=11 gross_spread=$41.470055 hedge_fees=$76.86614 net=$-4309.239664 residual=$-4273.843579
- taker_baseline: fills=571 gross_spread=$0.0 hedge_fees=$0.0 net=$-4319.288893 residual=$-4319.288893

Non-verdict audit over sealed artifacts only. EVAL-190 Stage-1 must target largest_measured_loss_component with exactly one new traded form, defined only after the EVAL-189 terminal seal.

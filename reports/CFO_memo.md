# CFO Memo: Zippto Night Owl (Midnight–4 AM)

## Decision
**Stop the blanket night free-delivery waiver and consolidate night operations to high-density night stores.** Night delivery is currently contribution-margin negative (-₹21.52/order vs +₹97.17/order in the day). Free delivery grows order frequency (+14.85%) but burns additional margin (-₹24.62/assigned user vs -₹5.36 control) with no AOV uplift.

## 3 Pieces of Evidence
1. **Unit Economics:** Since launch, Night CM/order = **-₹21.52** vs Day **+₹97.17**. Night orders pay ₹58 rider cost (vs ₹34 day) and absorb ₹70.23/order of night store-night fixed costs (₹23L across 16 stores × 56 nights / 29,343 orders). All 4 cities are negative; **Gurugram is worst at -₹22.55/night order**.
2. **Experiment Readout:** Free delivery lifted night orders per assigned user from 0.6501 (control) to 0.7467 (+14.85%, p<0.0001, 95% CI +10.1% to +19.9%), but the lift decayed from **+36.6% in Week 1 to ~0% in Week 8** (novelty effect). AOV difference was insignificant (-₹0.99, p=0.71) and conversion difference was only +0.35pp.
3. **Demand Quality:** Night share is **16.89%** of since-launch orders, AOV is lower (₹475.08 vs ₹575.30), refund rate is higher (**2.79% vs 1.81%**), though on-time is better (80.31% vs 66.58%). Repeat rate among night users is high (85.72%, 8,968 users), showing habit exists—but the current subsidy is the wrong lever.

## Key Risks
- **Habit loss:** Abruptly closing nights could churn the 8,968 repeat night users; phase out the fee waiver and keep minimal store coverage first.
- **Fixed cost trap:** Night store costs apply even on zero-order store-nights; consolidating stores reduces idle fixed cost.
- **Data caveats:** Cleaned 3,702 duplicate rows, 900 test orders, standardized 13 city spellings, converted 102,224 UTC legacy rows to IST; 33 since-launch refunds lacked matched base orders and used timestamp hour fallback.

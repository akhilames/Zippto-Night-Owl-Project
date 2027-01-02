# Heterogeneous Effects of Free-Delivery Subsidies in Night-Time Quick Commerce: A Causal Machine Learning Analysis

## Abstract
We analyze midnight-to-4 AM grocery delivery unit economics and a free-delivery randomized experiment across 316,981 cleaned delivered orders (from 340,249 raw orders) in four Indian cities. Night orders have a negative contribution margin of -₹21.52 per order versus +₹97.17 in the day. While free delivery increases night orders per assigned user by +14.85% (p<0.0001), Causal Forest heterogeneous treatment effects and DoWhy refutation show the effect is robust to placebo and random common cause tests (ATE = 0.0966; placebo = -0.0006) yet decays from +36.6% in Week 1 to ~0% in Week 8, indicating a strong novelty effect.

## 1. Introduction
Zippto launched midnight-to-4 AM delivery in four cities and waived delivery fees for a random half of users. The CFO argues nights burn cash, while Growth argues they build habit. We answer three questions: (RQ1) Are night orders margin-positive? (RQ2) Is the free-delivery lift causal and durable? (RQ3) Which customer/city segments benefit most?

## 2. Data & Cleaning (M1)
- Raw rows: 340,249
- Duplicates removed (order_id): 3,702 -> 336,547
- Test orders removed (is_test=True): 900 -> 335,647
- Delivered clean orders: 316,981
- City standardization: 13 variants -> 4 cities (0 nulls)
- UTC to IST: 102,224 legacy_pos rows converted (+5:30)
- Refunds: 10,005 negative rows separated; `-R` suffix stripped for linking (5,677 matched since launch, 33 fallback by hour)

## 3. Methodology
- Night = 00:00–04:00 IST; Since launch = 28 Sep 2026 00:00 IST.
- Net Revenue = 0.22*(GMV - discount) + delivery_fee.
- Costs = rider cost by hour (₹58 night / ₹34 day) + packaging ₹7 + night store cost (₹2,300 * 16 stores * 56 nights / 29,343 night orders = ₹70.23/order).
- Experiment: Welch t-test, bootstrap 95% CI (2,000 iterations), novelty by week.
- Causal ML: CausalForestDML for Heterogeneous Treatment Effects (HTE).
- Robustness: DoWhy refutation (placebo treatment & random common cause).

## 4. Results (12 Questions + M2/M4)
1. Delivered orders after cleaning: 316,981
2. Net GMV since launch: Bengaluru ₹32.12M, Mumbai ₹29.16M, Gurugram ₹17.01M, Hyderabad ₹16.81M
3. Night share since launch: 16.89%
4. AOV: Night ₹475.08 vs Day ₹575.30
5. On-time %: Night 80.31% vs Day 66.58%
6. CM/order: Night -₹21.52 vs Day +₹97.17
7. Worst night city: Gurugram (-₹22.55/order)
8. Night repeat rate: 85.72% (8,968 customers)
9. Refund rate: Night 2.79% vs Day 1.81%
10. Duplicates removed: 3,702
11. UTC raw rows: 102,224
12. Experiment: FD 0.7467 vs Control 0.6501 night orders/assigned user -> +14.85% lift (Welch p<0.0001, 95% CI 10.1%–19.93%)

## 5. Causal ML & Robustness (New Models)
- CausalForestDML ATE: 0.0864 (95% CI [-0.2718, 0.4445])
- HTE by city: Gurugram 0.1247, Mumbai 0.1198, Hyderabad 0.0680, Bengaluru 0.0565
- HTE by pre-launch order quartile: Q1 0.0737, Q2 0.0836, Q3 0.0922, Q4 0.1046
- DoWhy Refutation: Estimated ATE = 0.0966; Placebo ATE = -0.0006; Random common cause ATE = 0.0966
- Novelty effect: Lift decays from +36.6% (Week 1) to ~0% (Week 8)

## 6. Discussion, CFO Memo & Limitations
- Decision: Stop blanket night free delivery; consolidate night stores and test tiered night pricing.
- Risks: Churn of 8,968 repeat night users; idle fixed store-night costs; synthetic 8-week dataset limits long-term LTV conclusions.
- AI Usage: AI helped draft Pandas/SQL/Streamlit code and statistical tests; three AI errors (city mapping spaces/case, tz-aware UTC crash, refund `-R` join) were caught and fixed.

## 7. References
- Quick Commerce in India (Zenodo, 2025)
- Shipsy Dark Store Unit Economics (2026)
- DoorDash Causal ML for Promotions (KDD 2025)
- Bhave, Free Shipping Wear-out & Heterogeneous Effects (UT Dallas)
- EconML & DoWhy documentation

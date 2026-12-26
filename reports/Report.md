# Zippto Night Owl – Final Report

- **Live Dashboard:** https://7weeoy9hzsm6fftn3r37v8.streamlit.app
- **GitHub Repo:** https://github.com/akhilames/Zippto-Night-Owl-Project

## M1 Data Quality
Raw 340,249 rows -> removed 3,702 duplicates -> removed 900 test orders -> 316,981 delivered orders. Standardized 13 city spellings to 4 cities; converted 102,224 UTC legacy_pos rows to IST; separated 10,005 refund rows (`-R` suffix).

## M2 Unit Economics & M3 12 Questions
See full table: [answer_table.md](answer_table.md)

## M4 Experiment Readout
Free delivery vs control (balanced, p=0.34):
- Night orders per assigned user: FD 0.7467 vs Control 0.6501 -> **+14.85% lift** (95% CI +10.1% to +19.93%, Welch p<0.0001).
- AOV diff -₹0.99 (p=0.71), conversion +0.35pp, CM/order -₹24.73 (p<0.0001).
- Novelty effect: lift fell from +36.6% in Week 1 to ~0% in Week 8.

## M6 CFO Memo
See [CFO_memo.md](CFO_memo.md) — Stop blanket night free delivery; night CM/order is -₹21.52 vs +₹97.17 day; Gurugram worst at -₹22.55.

## M7 AI Judgment
See [AI_judgment.md](AI_judgment.md) — AI helped with pandas/stat code; caught 3 AI mistakes (city mapping spaces, tz-aware comparison crash, refund `-R` join).

## Bonus Analysis
See [Bonus.md](Bonus.md) — Night users day orders per user (3.98 vs 3.97) and 4-week night forecast (Week 9-12: 3436, 3384, 3332, 3281).

## M1 Data Quality Audit (Before -> After)
| Issue | Before | Fix | After |
|---|---|---|---|
| Raw rows | 340,249 | - | 340,249 |
| Duplicate order_id rows | 3,702 extra | drop_duplicates(order_id, keep='first') | 336,547 |
| Test orders (`is_test=True`) | 900 | filter out | 335,647 |
| City spellings | 13 variants / 4 cities | strip + lower + map | 0 nulls, 4 cities |
| UTC timestamps (`legacy_pos`) | 102,224 | +5:30 convert to IST | 0 UTC rows |
| Refunds (negative rows, `-R`) | 10,005 total | separate refunds, strip `-R` to link | 5,710 since launch linked |
| Delivered clean orders (Q1) | - | status == DELIVERED | 316,981 |

## Queries
Full SQL for all 12 questions: `sql/12_questions.sql`

## M1 Data Quality Audit (Before -> After)
| Issue | Before | Fix | After |
|---|---|---|---|
| Raw rows | 340,249 | - | 340,249 |
| Duplicate order_id rows | 3,702 extra | drop_duplicates(order_id, keep='first') | 336,547 |
| Test orders (`is_test=True`) | 900 | filter out | 335,647 |
| City spellings | 13 variants / 4 cities | strip + lower + map | 0 nulls, 4 cities |
| UTC timestamps (`legacy_pos`) | 102,224 | +5:30 convert to IST | 0 UTC rows |
| Refunds (negative rows, `-R`) | 10,005 total | separate refunds, strip `-R` to link | 5,710 since launch linked |
| Delivered clean orders (Q1) | - | status == DELIVERED | 316,981 |

## Queries
Full SQL for all 12 questions: `sql/12_questions.sql`

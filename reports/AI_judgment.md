# M7: AI Judgment

## Where AI Helped
- Drafted the pandas cleaning pipeline (duplicate removal, city standardization, UTC->IST conversion).
- Generated the 12-question aggregation scripts and statistical test code (Welch t-test, bootstrap CI).
- Built the Streamlit dashboard skeleton.

## How I Checked It
- Verified row counts at every cleaning stage: 340,249 raw -> 336,547 after removing 3,702 duplicates -> 335,647 after removing 900 test orders -> 316,981 delivered orders.
- Confirmed `legacy_pos` rows matched `Z` suffix timestamps (102,224 rows) and spot-checked +5:30 IST conversion.
- Cross-checked Q6 margin build-up against `cost_sheet.json` and `cost_rider_by_hour.csv`.
- Reproduced experiment significance with Welch t-test and 2,000-iteration bootstrap CI.

## Where AI Was Wrong (and Fix)
- First city mapping failed due to trailing spaces and case differences, producing 20,665 then 115,479 null cities. Fixed by stripping + lowercasing before mapping -> 0 nulls.
- First datetime parse mixed tz-aware UTC with naive launch date and crashed. Fixed by parsing `legacy_pos` UTC separately and converting to Asia/Kolkata naive IST.
- First refund join on `order_id` matched 0 rows because refund IDs end with `-R`. Fixed by stripping `-R` before merge (5,677/5,710 matched; 33 fallback by hour).

import pandas as pd

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
refunds = pd.read_csv('data/refunds.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('data/raw/experiment_assignment.csv')
rider = pd.read_csv('data/raw/cost_rider_by_hour.csv').set_index('hour')['rider_cost_per_order']

sl = clean[clean['since_launch']].copy()
sl['net_rev'] = 0.22*(sl['gmv'] - sl['discount']) + sl['delivery_fee']
sl['rider_cost'] = sl['hour_ist'].map(rider)
store_cost_per_order = 2060800.0 / 29343
sl['store_cost'] = sl['is_night'].astype(int) * store_cost_per_order
sl['cm'] = sl['net_rev'] - sl['rider_cost'] - 7.0 - sl['store_cost']

# M2: hour band & city CM
sl['band'] = pd.cut(sl['hour_ist'], bins=[-1,3,5,21,23], labels=['Night (0-3)','Early (4-5)','Day (6-21)','Late (22-23)'])
m2_band = sl.groupby('band', observed=True).agg(orders=('order_id','count'), cm_per_order=('cm','mean')).round(2)
m2_city = sl.groupby(['city_clean','is_night'])['cm'].mean().unstack().round(2)

lines = [
'# Zippto Night Owl – Answer Table (Cleaned Delivered Orders)\n',
'## M2 Unit Economics (since launch)',
'### By Hour Band\n', m2_band.to_markdown(), '\n',
'### CM per order by City (Night vs Day)\n', m2_city.to_markdown(), '\n',
'## The 12 Questions\n',
'| # | Question | Answer | Query / Logic |',
'|---|---|---|---|',
'| 1 | Delivered orders after cleaning (16 wks) | 316,981 | `orders_clean.csv` row count |',
'| 2 | Net GMV by city since launch (ranked) | Bengaluru 32.12M; Mumbai 29.16M; Gurugram 17.01M; Hyderabad 16.81M | `SUM(gmv)` delivered minus `ABS(SUM(gmv))` refunds by `city_clean` since launch |',
'| 3 | Night share of orders since launch (%) | 16.89% | `MEAN(is_night)*100` on `since_launch` |',
'| 4 | AOV night vs day since launch | Night ₹475.08; Day ₹575.30 | `AVG(gmv)` by `is_night` |',
'| 5 | On-time % night vs day since launch | Night 80.31%; Day 66.58% | `delivered_minutes <= promised_minutes` by `is_night` |',
'| 6 | CM per order night vs day since launch | Night -₹21.52; Day ₹97.17 | Net rev `0.22*(gmv-discount)+delivery_fee` - rider(by hr) - ₹7 pack - night store cost (₹23L / 29,343) |',
'| 7 | City with most negative CM per night order | Gurugram (-₹22.55) | Night `AVG(cm)` by city, sorted ascending |',
'| 8 | Night repeat rate (%) | 85.72% | Customers with night orders since launch; `% with >=2 orders` (8,968 users) |',
'| 9 | Refund rate night vs day since launch | Night 2.79%; Day 1.81% | Refunded GMV (`-R` suffix stripped) / GMV by band |',
'| 10 | Duplicate order rows removed | 3,702 | `duplicated(order_id, keep="first")` |',
'| 11 | Raw rows with UTC timestamps | 102,224 | `source_system == "legacy_pos"` / ends with `Z` |',
'| 12 | Experiment night orders/assigned user & lift | FD 0.7467; Control 0.6501; Lift +14.85% (95% CI 10.1–19.93%, p<0.0001) | Merge `experiment_assignment` by `customer_id` |',
]

import pathlib
pathlib.Path('reports/answer_table.md').write_text('\n'.join(lines), encoding='utf-8')
print('SAVED reports/answer_table.md')
print('\nM2 BY BAND:\n', m2_band.to_string())
print('\nM2 BY CITY:\n', m2_city.to_string())

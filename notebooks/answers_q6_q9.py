import pandas as pd

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
refunds = pd.read_csv('data/refunds.csv', parse_dates=['created_at_ist'])
stores = pd.read_csv('data/raw/stores.csv')
rider = pd.read_csv('data/raw/cost_rider_by_hour.csv').set_index('hour')['rider_cost_per_order']

sl = clean[clean['since_launch']].copy()
sl['net_rev'] = 0.22*(sl['gmv'] - sl['discount']) + sl['delivery_fee']
sl['rider_cost'] = sl['hour_ist'].map(rider)

# night store cost: night_enabled stores x nights since launch
night_stores = int(stores['night_enabled'].sum())
max_date = sl['created_at_ist'].max().normalize()
nights = pd.date_range('2026-09-28', max_date, freq='D')
n_nights = len(nights)
total_store_cost = 2300.0 * night_stores * n_nights
night_orders = int(sl['is_night'].sum())
store_cost_per_night_order = total_store_cost / night_orders
print('NIGHT_STORES', night_stores, 'NIGHTS', n_nights, 'TOTAL_STORE_COST', total_store_cost)
print('NIGHT_ORDERS', night_orders, 'STORE_COST_PER_NIGHT_ORDER', round(store_cost_per_night_order,2))

sl['store_cost'] = sl['is_night'].astype(int) * store_cost_per_night_order
sl['cm'] = sl['net_rev'] - sl['rider_cost'] - 7.0 - sl['store_cost']

print('\nQ6 CM PER ORDER night/day:')
print(sl.groupby('is_night')['cm'].mean().round(2).to_string())

print('\nQ7 CM PER NIGHT ORDER BY CITY:')
q7 = sl[sl['is_night']].groupby('city_clean')['cm'].mean().sort_values()
print(q7.round(2).to_string())

# Q8 night repeat rate
nc = sl[sl['is_night']].groupby('customer_id').size()
q8 = (nc >= 2).mean()*100
print('\nQ8 NIGHT REPEAT RATE %', round(q8,2), 'customers', len(nc))

# Q9 refund rate night/day since launch (join refunds to delivered order band)
ref_sl = refunds[refunds['created_at_ist'] >= pd.Timestamp('2026-09-28')].copy()
ref_sl = ref_sl.merge(sl[['order_id','is_night']], on='order_id', how='left')
ref_sl['is_night'] = ref_sl['is_night'].fillna(False)
gmv_band = sl.groupby('is_night')['gmv'].sum()
ref_band = ref_sl.groupby('is_night')['gmv'].sum().abs()
q9 = (ref_band / gmv_band)*100
print('\nQ9 REFUND RATE % night/day:')
print(q9.round(2).to_string())

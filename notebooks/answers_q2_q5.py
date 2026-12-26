import pandas as pd

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
refunds = pd.read_csv('data/refunds.csv', parse_dates=['created_at_ist'])

sl = clean[clean['since_launch']].copy()
print('Q1', len(clean))
print('SINCE_LAUNCH', len(sl))

# Q2 net GMV by city = GMV - refunds (since launch)
ref_sl = refunds[refunds['created_at_ist'] >= pd.Timestamp('2026-09-28')]
gmv_city = sl.groupby('city_clean')['gmv'].sum()
ref_city = ref_sl.groupby('city_clean')['gmv'].sum().abs()
q2 = (gmv_city - ref_city.reindex(gmv_city.index, fill_value=0)).sort_values(ascending=False)
print('\nQ2 NET GMV BY CITY (since launch, ranked):')
print(q2.round(2).to_string())

# Q3 share night
q3 = sl['is_night'].mean() * 100
print('\nQ3 NIGHT SHARE %', round(q3, 2))

# Q4 AOV night vs day
q4 = sl.groupby('is_night')['gmv'].mean()
print('\nQ4 AOV NIGHT/DAY:')
print(q4.round(2).to_string())

# Q5 on-time %
sl['on_time'] = sl['delivered_minutes'] <= sl['promised_minutes']
q5 = sl.groupby('is_night')['on_time'].mean() * 100
print('\nQ5 ON-TIME % NIGHT/DAY:')
print(q5.round(2).to_string())

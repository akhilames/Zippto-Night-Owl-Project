import pandas as pd, numpy as np

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
sl = clean[clean['since_launch']].copy()
sl['week'] = ((sl['created_at_ist'] - pd.Timestamp('2026-09-28')).dt.days // 7) + 1

# Bonus 1: Night users day ordering
night_users = set(sl.loc[sl['is_night'], 'customer_id'].unique())
sl['is_night_user'] = sl['customer_id'].isin(night_users)
day = sl[~sl['is_night']]
b1 = day.groupby('is_night_user').agg(day_orders=('order_id','count'), day_gmv=('gmv','sum'), users=('customer_id','nunique'))
b1['orders_per_user'] = b1['day_orders'] / b1['users']
b1['gmv_per_user'] = b1['day_gmv'] / b1['users']

# Bonus 2: 4-week night demand forecast (simple linear trend on weekly night orders)
wk = sl[sl['is_night']].groupby('week')['order_id'].count().reindex(range(1,9), fill_value=0)
x = wk.index.values
y = wk.values
m, c = np.polyfit(x, y, 1)
future_weeks = np.arange(9, 13)
forecast = np.maximum(0, m*future_weeks + c).round(0)

lines = [
'# Bonus Analysis\n',
'## Bonus 1: Night users day orders per user',
b1.round(2).to_markdown(), '\n',
'## Bonus 2: 4-week Night Demand Forecast (weekly night orders)',
'Historical weekly night orders (Week 1-8):\n',
wk.to_frame('night_orders').to_markdown(), '\n',
'Forecast (Week 9-12):\n',
pd.DataFrame({'week': future_weeks, 'forecast_night_orders': forecast}).to_markdown(),
]
open('reports/Bonus.md','w',encoding='utf-8').write('\n'.join(lines))
print('SAVED reports/Bonus.md')
print('BONUS1:\n', b1.round(2).to_string())
print('FORECAST W9-12:', forecast.tolist())

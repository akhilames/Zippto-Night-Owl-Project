import pandas as pd, numpy as np
from scipy import stats

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('data/raw/experiment_assignment.csv')
rider = pd.read_csv('data/raw/cost_rider_by_hour.csv').set_index('hour')['rider_cost_per_order']

sl = clean[clean['since_launch'] & clean['is_night']].copy()
sl = sl.merge(exp[['customer_id','experiment_group']], on='customer_id')
sl['net_rev'] = 0.22*(sl['gmv']-sl['discount']) + sl['delivery_fee']
sl['rider_cost'] = sl['hour_ist'].map(rider)
store_cost_per_order = 2060800.0/29343
sl['cm'] = sl['net_rev'] - sl['rider_cost'] - 7.0 - store_cost_per_order

def compare(col, label):
    fd = sl.loc[sl['experiment_group'].eq('free_delivery'), col]
    ct = sl.loc[sl['experiment_group'].eq('control'), col]
    t, p = stats.ttest_ind(fd, ct, equal_var=False)
    print(f'{label}: fd={fd.mean():.2f} ct={ct.mean():.2f} diff={fd.mean()-ct.mean():.2f} p={p:.4f}')

compare('gmv', 'AOV (night, per order)')
compare('cm', 'CM per order (night)')

# frequency per assigned user already done; conversion proxy = at least 1 night order
cnt = sl.groupby('customer_id')['order_id'].count()
df = exp.copy(); df['night_orders'] = df['customer_id'].map(cnt).fillna(0)
df['converted'] = df['night_orders'] > 0
conv_fd = df.loc[df['experiment_group'].eq('free_delivery'),'converted'].mean()
conv_ct = df.loc[df['experiment_group'].eq('control'),'converted'].mean()
print(f'Conversion (>=1 night order): fd={conv_fd:.3f} ct={conv_ct:.3f} diff={(conv_fd-conv_ct)*100:.2f}pp')

# margin per assigned user (total CM / assigned users)
grp = sl.groupby('experiment_group')['cm'].sum()
users = exp['experiment_group'].value_counts()
print('\nCM per assigned user:')
print((grp/users).round(2).to_string())

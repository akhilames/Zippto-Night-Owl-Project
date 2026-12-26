import pandas as pd

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('data/raw/experiment_assignment.csv')

print('EXP_SHAPE', exp.shape)
print('GROUP_COUNTS', exp['experiment_group'].value_counts().to_dict())
print('UNIQUE_USERS', exp['customer_id'].nunique())

sl = clean[clean['since_launch'] & clean['is_night']].copy()
sl = sl.merge(exp[['customer_id','experiment_group']], on='customer_id', how='left')
print('NIGHT_ORDERS_SL', len(sl), 'UNMATCHED_USERS', int(sl['experiment_group'].isna().sum()))

orders_per_user = sl.groupby('experiment_group')['order_id'].count()
users = exp.groupby('experiment_group')['customer_id'].nunique()

res = (orders_per_user / users).rename('night_orders_per_assigned_user')
print('\nQ12 NIGHT ORDERS PER ASSIGNED USER:')
print(res.round(4).to_string())
fd = res.get('free_delivery'); ct = res.get('control')
print('LIFT %', round((fd/ct - 1)*100, 2))

# also total night orders by group
print('\nNIGHT ORDERS BY GROUP', orders_per_user.to_dict())
print('ASSIGNED USERS', users.to_dict())

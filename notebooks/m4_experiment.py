import pandas as pd, numpy as np
from scipy import stats

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('data/raw/experiment_assignment.csv')

# --- Randomization check ---
n = exp['experiment_group'].value_counts()
print('GROUP SIZES', n.to_dict())
chi, p = stats.chisquare(n.values)
print('BALANCE CHI2 p-value', round(p, 4))

# --- Night orders per assigned user ---
sl = clean[clean['since_launch'] & clean['is_night']]
cnt = sl.groupby('customer_id')['order_id'].count()
df = exp.copy()
df['night_orders'] = df['customer_id'].map(cnt).fillna(0)

fd = df.loc[df['experiment_group'].eq('free_delivery'), 'night_orders']
ct = df.loc[df['experiment_group'].eq('control'), 'night_orders']
print('\nMEAN fd', round(fd.mean(),4), 'control', round(ct.mean(),4))
print('LIFT %', round((fd.mean()/ct.mean()-1)*100,2))

t, pval = stats.ttest_ind(fd, ct, equal_var=False)
print('WELCH t', round(t,3), 'p-value', pval)

# bootstrap 95% CI for lift
rng = np.random.default_rng(42)
lifts = []
for _ in range(2000):
    b_fd = rng.choice(fd.values, len(fd), replace=True).mean()
    b_ct = rng.choice(ct.values, len(ct), replace=True).mean()
    lifts.append(b_fd/b_ct - 1)
lo, hi = np.percentile(lifts, [2.5, 97.5])
print('LIFT 95% CI %', round(lo*100,2), 'to', round(hi*100,2))

# --- Novelty: lift by week since launch ---
sl2 = sl.merge(exp[['customer_id','experiment_group']], on='customer_id')
sl2['week'] = ((sl2['created_at_ist'] - pd.Timestamp('2026-09-28')).dt.days // 7) + 1
wk = sl2.groupby(['week','experiment_group']).size().unstack(fill_value=0)
wk['users_fd'] = n.get('free_delivery'); wk['users_ct'] = n.get('control')
wk['per_user_fd'] = wk['free_delivery']/wk['users_fd']
wk['per_user_ct'] = wk['control']/wk['users_ct']
wk['lift_%'] = (wk['per_user_fd']/wk['per_user_ct']-1)*100
print('\nNOVELTY BY WEEK:')
print(wk[['per_user_fd','per_user_ct','lift_%']].round(3).to_string())

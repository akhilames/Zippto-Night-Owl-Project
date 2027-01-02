import pandas as pd, numpy as np
from econml.dml import CausalForestDML
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('data/raw/experiment_assignment.csv')

# user-level outcomes & covariates from all 16 weeks clean orders
pre = clean[~clean['since_launch']].groupby('customer_id')['order_id'].count()
sl_night = clean[clean['since_launch'] & clean['is_night']].groupby('customer_id')['order_id'].count()
sl_day = clean[clean['since_launch'] & (~clean['is_night'])].groupby('customer_id')['order_id'].count()
user_city = clean.groupby('customer_id')['city_clean'].agg(lambda s: s.mode().iloc[0])

df = exp.copy()
df['Y'] = df['customer_id'].map(sl_night).fillna(0).astype(float)
df['T'] = (df['experiment_group'] == 'free_delivery').astype(int)
df['pre_launch_orders'] = df['customer_id'].map(pre).fillna(0).astype(float)
df['day_orders_sl'] = df['customer_id'].map(sl_day).fillna(0).astype(float)
df['city'] = df['customer_id'].map(user_city).fillna('Unknown')

X = pd.get_dummies(df[['pre_launch_orders','day_orders_sl','city']], drop_first=False).astype(float)
Y = df['Y'].values
T = df['T'].values

est = CausalForestDML(
    model_y=RandomForestRegressor(n_estimators=100, random_state=42),
    model_t=RandomForestClassifier(n_estimators=100, random_state=42),
    discrete_treatment=True, n_estimators=200, min_samples_leaf=20, random_state=42
)
est.fit(Y, T, X=X)

ate = est.ate(X=X)
lo, hi = est.ate_interval(X=X, alpha=0.05)
df['hte'] = est.effect(X=X)

lines = []
lines.append(f"ATE: {ate:.4f} | 95% CI: [{lo:.4f}, {hi:.4f}]")
lines.append("\nHTE by City:")
city_hte = df.groupby('city')['hte'].mean().sort_values(ascending=False).round(4)
lines.append(city_hte.to_string())

df['pre_bucket'] = pd.qcut(df['pre_launch_orders'], q=4, duplicates='drop')
lines.append("\nHTE by Pre-launch Order Quartile:")
pre_hte = df.groupby('pre_bucket', observed=True)['hte'].mean().round(4)
lines.append(pre_hte.to_string())

open('reports/paper_hte_summary.txt','w',encoding='utf-8').write('\n'.join(lines))
print('\n'.join(lines))
print('\nSAVED reports/paper_hte_summary.txt')

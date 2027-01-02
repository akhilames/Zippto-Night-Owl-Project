import pandas as pd, numpy as np
from dowhy import CausalModel
from sklearn.ensemble import RandomForestRegressor

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
exp = pd.read_csv('data/raw/experiment_assignment.csv')

sl_night = clean[clean['since_launch'] & clean['is_night']].groupby('customer_id')['order_id'].count()
pre = clean[~clean['since_launch']].groupby('customer_id')['order_id'].count()

df = exp.copy()
df['night_orders'] = df['customer_id'].map(sl_night).fillna(0).astype(float)
df['treatment'] = (df['experiment_group'] == 'free_delivery').astype(int)
df['pre_launch_orders'] = df['customer_id'].map(pre).fillna(0).astype(float)
df['rand_cov'] = np.random.default_rng(42).normal(size=len(df))

model = CausalModel(
    data=df,
    treatment='treatment',
    outcome='night_orders',
    common_causes=['pre_launch_orders']
)
identified = model.identify_effect()
est = model.estimate_effect(identified, method_name="backdoor.linear_regression")
ate = float(est.value)

# Refutation 1: placebo treatment
placebo = model.refute_estimate(identified, est, method_name="placebo_treatment_refuter", placebo_type="permute")
# Refutation 2: random common cause
rcc = model.refute_estimate(identified, est, method_name="random_common_cause")

lines = [
    f"Estimated ATE (linear regression, controlling pre_launch_orders): {ate:.4f}",
    f"Placebo treatment ATE: {placebo.new_effect:.4f} (should be ~0)",
    f"Random common cause ATE: {rcc.new_effect:.4f} (should be close to original)",
]
open('reports/paper_refutation.txt','w',encoding='utf-8').write('\n'.join(lines))
print('\n'.join(lines))
print('SAVED reports/paper_refutation.txt')

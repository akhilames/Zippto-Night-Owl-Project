import pandas as pd

clean = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
refunds = pd.read_csv('data/refunds.csv', parse_dates=['created_at_ist'])

sl = clean[clean['since_launch']].copy()
ref_sl = refunds[refunds['created_at_ist'] >= pd.Timestamp('2026-09-28')].copy()
ref_sl['base_order_id'] = ref_sl['order_id'].str.replace(r'-R$', '', regex=True)

m = ref_sl.merge(sl[['order_id','is_night']], left_on='base_order_id', right_on='order_id', how='left', suffixes=('','_o'))
print('REFUND_SL_ROWS', len(ref_sl), 'MATCHED', int(m['is_night'].notna().sum()), 'UNMATCHED', int(m['is_night'].isna().sum()))

# fallback: use refund timestamp hour for unmatched
m['is_night_final'] = m['is_night'].fillna(m['created_at_ist'].dt.hour.between(0,3))

gmv_band = sl.groupby('is_night')['gmv'].sum()
ref_band = m.groupby('is_night_final')['gmv'].sum().abs()
q9 = (ref_band / gmv_band) * 100
print('\nQ9 REFUND RATE % night/day:')
print(q9.round(2).to_string())
print('\nGMV band:', gmv_band.round(2).to_dict())
print('Refund band:', ref_band.round(2).to_dict())

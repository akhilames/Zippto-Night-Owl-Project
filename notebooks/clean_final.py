import pandas as pd

df = pd.read_csv('data/raw/orders.csv')
raw_n = len(df)

city_map = {'gurugram':'Gurugram','gurgaon':'Gurugram','mumbai':'Mumbai','bombay':'Mumbai',
            'bengaluru':'Bengaluru','bangalore':'Bengaluru','blr':'Bengaluru',
            'hyderabad':'Hyderabad','hyd':'Hyderabad'}
df['city_clean'] = df['city'].str.strip().str.lower().map(city_map)

utc_mask = df['source_system'].eq('legacy_pos')
df['created_at_ist'] = pd.NaT
df.loc[utc_mask, 'created_at_ist'] = pd.to_datetime(df.loc[utc_mask, 'created_at'], utc=True).dt.tz_convert('Asia/Kolkata').dt.tz_localize(None)
df.loc[~utc_mask, 'created_at_ist'] = pd.to_datetime(df.loc[~utc_mask, 'created_at'], errors='coerce')
print('TZ_DTYPE', df['created_at_ist'].dtype)
print('BAD_TS', int(df['created_at_ist'].isna().sum()))

dup_extra = int(df.duplicated(subset=['order_id'], keep='first').sum())
df = df.drop_duplicates(subset=['order_id'], keep='first')
after_dedup = len(df)

test_n = int(df['is_test'].sum())
df = df[~df['is_test']]
after_test = len(df)

refunds = df[df['status'].eq('REFUNDED')].copy()
clean = df[df['status'].eq('DELIVERED')].copy()

clean['hour_ist'] = clean['created_at_ist'].dt.hour
clean['is_night'] = clean['hour_ist'].between(0,3)
clean['since_launch'] = clean['created_at_ist'] >= pd.Timestamp('2026-09-28 00:00:00')

clean.to_csv('data/orders_clean.csv', index=False)
refunds.to_csv('data/refunds.csv', index=False)

print('RAW_ROWS', raw_n)
print('UTC_ROWS_Q11', int(utc_mask.sum()))
print('DUP_REMOVED_Q10', dup_extra)
print('AFTER_DEDUP', after_dedup)
print('TEST_REMOVED', test_n)
print('AFTER_TEST', after_test)
print('REFUND_ROWS', len(refunds))
print('DELIVERED_CLEAN_Q1', len(clean))
print('SINCE_LAUNCH_ROWS', int(clean['since_launch'].sum()))
print('NIGHT_ROWS_ALL', int(clean['is_night'].sum()))

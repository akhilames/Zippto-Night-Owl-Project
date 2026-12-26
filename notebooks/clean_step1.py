import pandas as pd

df = pd.read_csv('data/raw/orders.csv')

city_map = {
    'gurugram':'Gurugram','gurgaon':'Gurugram',
    'mumbai':'Mumbai','bombay':'Mumbai',
    'bengaluru':'Bengaluru','bangalore':'Bengaluru','blr':'Bengaluru',
    'hyderabad':'Hyderabad','hyd':'Hyderabad'
}
df['city_clean'] = df['city'].str.strip().str.lower().map(city_map)
print('CITY_NULLS', int(df['city_clean'].isna().sum()))
print('CITY_COUNTS', df['city_clean'].value_counts().to_dict())
print('CITY_TOTAL', int(df['city_clean'].notna().sum()), 'RAW', len(df))

utc_mask = df['source_system'].eq('legacy_pos')
df['created_at_ist'] = pd.to_datetime(df['created_at'], errors='coerce')
df.loc[utc_mask, 'created_at_ist'] = df.loc[utc_mask, 'created_at_ist'] + pd.Timedelta(hours=5, minutes=30)

print('DUP_EXTRA_ROWS', int(df.duplicated(subset=['order_id'], keep='first').sum()))
df.to_csv('data/orders_interim.csv', index=False)
print('SAVED', df.shape)

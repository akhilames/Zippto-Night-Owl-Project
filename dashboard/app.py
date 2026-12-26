import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("Zippto Night Owl – Night vs Day Economics")

@st.cache_data
def load():
    df = pd.read_csv('data/orders_clean.csv', parse_dates=['created_at_ist'])
    exp = pd.read_csv('data/raw/experiment_assignment.csv')
    rider = pd.read_csv('data/raw/cost_rider_by_hour.csv').set_index('hour')['rider_cost_per_order']
    df = df[df['since_launch']].copy()
    df = df.merge(exp[['customer_id','experiment_group']], on='customer_id', how='left')
    df['net_rev'] = 0.22*(df['gmv'] - df['discount']) + df['delivery_fee']
    df['rider_cost'] = df['hour_ist'].map(rider)
    df['store_cost'] = df['is_night'].astype(int) * (2060800.0/29343)
    df['cm'] = df['net_rev'] - df['rider_cost'] - 7.0 - df['store_cost']
    df['on_time'] = df['delivered_minutes'] <= df['promised_minutes']
    df['band'] = df['is_night'].map({True:'Night (0-3)', False:'Day'})
    df['week'] = ((df['created_at_ist'] - pd.Timestamp('2026-09-28')).dt.days // 7) + 1
    return df

df = load()

c1, c2, c3, c4 = st.columns(4)
city = c1.multiselect("City", sorted(df['city_clean'].unique()), default=sorted(df['city_clean'].unique()))
band = c2.multiselect("Hour Band", ['Night (0-3)','Day'], default=['Night (0-3)','Day'])
week = c3.slider("Week since launch", 1, int(df['week'].max()), (1, int(df['week'].max())))
grp = c4.multiselect("Experiment Group", ['free_delivery','control'], default=['free_delivery','control'])

f = df[df['city_clean'].isin(city) & df['band'].isin(band) & df['week'].between(week[0], week[1]) & (df['experiment_group'].isin(grp) | df['experiment_group'].isna())]

m1, m2, m3, m4, m5, m6 = st.columns(6)
m1.metric("Orders", f"{len(f):,}")
m2.metric("GMV (₹)", f"{f['gmv'].sum():,.0f}")
m3.metric("AOV (₹)", f"{f['gmv'].mean():,.2f}")
m4.metric("CM / Order (₹)", f"{f['cm'].mean():,.2f}")
m5.metric("On-time %", f"{f['on_time'].mean()*100:.1f}%")
repeat = f.groupby('customer_id')['order_id'].count()
m6.metric("Repeat Rate %", f"{(repeat>=2).mean()*100:.1f}%")

st.subheader("Drill-down: City × Band")
st.dataframe(f.groupby(['city_clean','band']).agg(Orders=('order_id','count'), GMV=('gmv','sum'), AOV=('gmv','mean'), CM_per_order=('cm','mean'), On_time_pct=('on_time','mean')).round(2))

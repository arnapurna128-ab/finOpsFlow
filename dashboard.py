import streamlit as st
import pandas as pd

st.title("FinOpsFlow - Cloud Cost Intelligence")
df = pd.read_csv('data/cloud_cost.csv')
df['cost_per_customer'] = df['cost'] / df['customers']

st.metric("Total Cloud Cost", f"Rs {df['cost'].sum():,}")
st.metric("Avg Cost per Customer", f"Rs {df['cost_per_customer'].mean():.2f}")
st.subheader("Cost by Team")
st.bar_chart(df.groupby('team')['cost'].sum())
st.bar_chart(df.groupby('service')['cost'].sum())
st.line_chart(df.groupby('month')['cost'].sum())
st.dataframe(df)
if df['cost'].sum() > 10000:
    st.warning("Alert! Total cost is too high!")
    st.subheader("Cost by Month")
st.bar_chart(df.groupby('month')['cost'].sum())
st.subheader("Cost by Service")
st.bar_chart(df.groupby('service')['cost'].sum())

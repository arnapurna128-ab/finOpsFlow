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
df1 = pd.DataFrame({'column_name': ['old_data']})
df2 = pd.DataFrame({'column_name': ['new_data']}, index=['row_index1', 'row_index2'])

df1 = pd.concat([df1, df2], ignore_index=True)
df2 = pd.DataFrame({'column_name': ['new_data']}, index=['row_index1'])

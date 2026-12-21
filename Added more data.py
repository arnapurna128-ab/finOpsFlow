import streamlit as st
import pandas as pd
from pathlib import Path


csv_path = Path(__file__).resolve().parent / "data" / "cloud_cost.csv"

st.title("FinOpsFlow - Cloud Cost Intelligence")

if not csv_path.exists():
    st.error(f"Cloud cost data not found: {csv_path}")
    st.stop()

df = pd.read_csv(csv_path)
df["cost"] = pd.to_numeric(df["cost"], errors="coerce")
df["customers"] = pd.to_numeric(df["customers"], errors="coerce")
df["cost_per_customer"] = df["cost"].div(df["customers"].replace(0, pd.NA))

st.metric("Total Cloud Cost", f"Rs {df['cost'].sum():,}")
st.metric("Avg Cost per Customer", f"Rs {df['cost_per_customer'].mean():.2f}")
st.subheader("Cost by Team")
st.bar_chart(df.groupby('team')['cost'].sum())
st.subheader("Cost by Service")
st.bar_chart(df.groupby('service')['cost'].sum())
st.subheader("Cost by Month")
st.line_chart(df.groupby('month')['cost'].sum())
st.dataframe(df)
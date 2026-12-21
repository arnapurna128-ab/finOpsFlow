import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="FinOpsFlow", layout="wide")
st.title("FinOpsFlow - Cloud Cost Intelligence")
st.write("Team Lead: Arnapurna Dash | Team: Pradeep, Bhanu Prakash, Sevanthi")

<<<<<<< HEAD
file = Path(__file__).parent / "data" / "cloud_cost_cleaned.csv"
if not file.exists():
    st.error("cloud_cost.csv file not found! Please run generate_data.py first.")
    st.stop()

df = pd.read_csv(file)
df["cost"] = pd.to_numeric(df["cost"], errors="coerce")
df["customers"] = pd.to_numeric(df["customers"], errors="coerce")
df = df.dropna(subset=["cost"])
df["cost_per_customer"] = df["cost"] / df["customers"].replace(0, pd.NA)

# Sidebar Filters
st.sidebar.header("Filters")
all_teams = ["All"] + sorted(df["team"].dropna().astype(str).unique().tolist())
all_services = ["All"] + sorted(df["service"].dropna().astype(str).unique().tolist())
all_months = ["All"] + sorted(df["month"].dropna().astype(str).unique().tolist())
selected_team = st.sidebar.selectbox("Select Team", all_teams)
selected_service = st.sidebar.selectbox("Select Service", all_services)
selected_month = st.sidebar.selectbox("Select Month", all_months)

filtered_df = df.copy()
if selected_team != "All":
    filtered_df = filtered_df[filtered_df["team"] == selected_team]
if selected_service != "All":
    filtered_df = filtered_df[filtered_df["service"] == selected_service]
if selected_month != "All":
    filtered_df = filtered_df[filtered_df["month"] == selected_month]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# KPI Metrics
total_cost = filtered_df["cost"].sum()
avg_cpc = filtered_df["cost_per_customer"].mean()
top_team = filtered_df.groupby("team")["cost"].sum().idxmax()
top_service = filtered_df.groupby("service")["cost"].sum().idxmax()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Cost", f"Rs. {total_cost:,.0f}")
col2.metric("Avg Cost per Customer", f"Rs. {avg_cpc:,.2f}")
col3.metric("Top Spending Team", top_team)
col4.metric("Top Cost Service", top_service)

# Cost Alert by Pradeep
budget = 200
if total_cost > budget:
    st.error(f"ALERT! Total Cost Rs. {total_cost:,.0f} exceeds Budget Rs. {budget}")
else:
    st.success(f"Cost is within Budget: Rs. {total_cost:,.0f}")

# Key Insights
st.subheader("Key Insights")
st.write(f"1. Highest spending team is **{top_team}**.")
st.write(f"2. Most expensive service is **{top_service}**.")
st.write(f"3. Total filtered records: **{len(filtered_df)}**.")

# Charts
st.subheader("Cost by Team")
st.bar_chart(filtered_df.groupby("team")["cost"].sum())

st.subheader("Cost by Service")
st.bar_chart(filtered_df.groupby("service")["cost"].sum())

st.subheader("Cost by Month")
st.line_chart(filtered_df.groupby("month")["cost"].sum())

if "region" in filtered_df.columns:
    st.subheader("Cost by Region")
    st.bar_chart(filtered_df.groupby("region")["cost"].sum())

st.subheader("Top 5 Expensive Records")
st.dataframe(filtered_df.sort_values("cost", ascending=False).head(5))

st.subheader("Filtered Data")
st.dataframe(filtered_df)
=======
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
>>>>>>> 5d6cb9792fcbf3d1609a1738ed96079bd5797c18

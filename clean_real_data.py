import pandas as pd

df = pd.read_csv("data/cloud_cost.csv", low_memory=False)
print("Original Rows:", len(df))

df = df.rename(columns={
    "ServiceName": "service",
    "BilledCost": "cost",
    "BillingPeriodStart": "month",
    "RegionName": "region",
    "ServiceCategory": "team"
})

df["cost"] = pd.to_numeric(df["cost"], errors="coerce")
df = df.dropna(subset=["cost", "service"])
df = df[df["cost"] > 0]

df["month"] = pd.to_datetime(df["month"], errors="coerce").dt.strftime("%Y-%m")
df = df.dropna(subset=["month"])

df["customers"] = 10
df["cost_per_customer"] = df["cost"] / df["customers"]

final = df[["team", "service", "month", "cost", "customers", "cost_per_customer", "region"]]
final.to_csv("data/cloud_cost_cleaned.csv", index=False)
print("Cleaned Rows:", len(final))

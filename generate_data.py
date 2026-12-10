import pandas as pd
import random

teams = ['Backend','Frontend','Data']
services = ['EC2','S3','RDS','Lambda']
rows = []
for month in ['2026-01','2026-02','2026-03','2026-04','2026-05','2026-06']:
    for team in teams:
        for service in services:
            rows.append({
                'month': month,
                'team': team,
                'service': service,
                'cost': random.randint(20000, 120000),
                'customers': random.randint(3000, 5000)
            })

df = pd.DataFrame(rows)
df.to_csv('data/cloud_cost.csv', index=False)
print("Data ban gaya!", len(df))
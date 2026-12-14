# Day 4 - Cost Forecast

def check_budget(spent, budget):
    percent_used = (spent / budget) * 100

    if percent_used >= 100:
        return f"CRITICAL: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    elif percent_used >= 80:
        return f"WARNING: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    else:
        return f"SAFE: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"

# Day 3 - Multi-service
services = {
    "EC2": 450,
    "S3": 200,
    "RDS": 350
}

budget = 1000
total_spent = 0

print("--- Service Wise Cost ---")
for service, cost in services.items():
    print(f"{service}: ${cost}")
    total_spent += cost

print("-------------------------")
print(f"Total Spent: ${total_spent} / Budget: ${budget}")
print(check_budget(total_spent, budget))

# Day 4 - Forecast for full month
# Assume today is Day 10 of 30 days
days_passed = 10
days_in_month = 30
daily_average = total_spent / days_passed
forecasted_total = daily_average * days_in_month

print("-------------------------")
print(f"Daily Average: ${daily_average:.1f}")
print(f"Forecasted Month-End Total: ${forecasted_total:.1f}")

if forecasted_total > budget:
    print(f"ALERT: Forecast ${forecasted_total:.1f} will EXCEED budget ${budget}!")
else:
    print(f"GOOD: Forecast ${forecasted_total:.1f} is within budget ${budget}")

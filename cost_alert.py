# Day 5 - Save Cost Report to File

def check_budget(spent, budget):
    percent_used = (spent / budget) * 100

    if percent_used >= 100:
        return f"CRITICAL: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    elif percent_used >= 80:
        return f"WARNING: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    else:
        return f"SAFE: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"

# Multi-service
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
status = check_budget(total_spent, budget)
print(status)

# Forecast
days_passed = 10
days_in_month = 30
daily_average = total_spent / days_passed
forecasted_total = daily_average * days_in_month

print("-------------------------")
print(f"Daily Average: ${daily_average:.1f}")
print(f"Forecasted Month-End Total: ${forecasted_total:.1f}")

if forecasted_total > budget:
    forecast_msg = f"ALERT: Forecast ${forecasted_total:.1f} will EXCEED budget ${budget}!"
else:
    forecast_msg = f"GOOD: Forecast ${forecasted_total:.1f} is within budget ${budget}"
print(forecast_msg)

# Day 5 - Save report to file
with open("cost_report.txt", "w") as file:
    file.write("=== FinOps Cost Report ===\n")
    for service, cost in services.items():
        file.write(f"{service}: ${cost}\n")
    file.write(f"Total Spent: ${total_spent} / Budget: ${budget}\n")
    file.write(f"Status: {status}\n")
    file.write(f"Forecasted Total: ${forecasted_total:.1f}\n")
    file.write(f"{forecast_msg}\n")

print("-------------------------")
print("Report saved to cost_report.txt")

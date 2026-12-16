# Day 6 - Most Expensive Service + Per-Service Alert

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

# Day 6 - Budget for each service
service_budgets = {
    "EC2": 400,
    "S3": 300,
    "RDS": 300
}

budget = 1000
total_spent = 0

print("--- Service Wise Cost ---")
for service, cost in services.items():
    print(f"{service}: ${cost} / Budget: ${service_budgets[service]}")
    print(check_budget(cost, service_budgets[service]))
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

# Day 6 - Find most expensive service
most_expensive = max(services, key=services.get)
print("-------------------------")
print(f"Most Expensive Service: {most_expensive} - ${services[most_expensive]}")
print(f"Tip: Check {most_expensive} first to save money!")

# Save report to file
with open("cost_report.txt", "w") as file:
    file.write("=== FinOps Cost Report ===\n")
    for service, cost in services.items():
        file.write(f"{service}: ${cost} / Budget: ${service_budgets[service]}\n")
    file.write(f"Total Spent: ${total_spent} / Budget: ${budget}\n")
    file.write(f"Status: {status}\n")
    file.write(f"Forecasted Total: ${forecasted_total:.1f}\n")
    file.write(f"{forecast_msg}\n")
    file.write(f"Most Expensive: {most_expensive} - ${services[most_expensive]}\n")

print("Report saved to cost_report.txt")

# FinOps Cost Alert System - Final Version
# Built by: Pradeep Kumar
# Features: Budget Alert, Forecast, Health Score, Savings Suggestion

from datetime import date

def check_budget(spent, budget):
    percent_used = (spent / budget) * 100
    if percent_used >= 100:
        return f"CRITICAL: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    elif percent_used >= 80:
        return f"WARNING: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    else:
        return f"SAFE: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"

def compare_months(current_total):
    print("-------------------------")
    print("--- Multi-Month Comparison ---")
    last_month = {"EC2": 420, "S3": 180, "RDS": 310}
    last_total = sum(last_month.values())
    diff = current_total - last_total
    percent = (diff / last_total) * 100
    print(f"Last Month Total : ${last_total}")
    print(f"This Month Total : ${current_total}")
    if diff > 0:
        print(f"Cost INCREASED by ${diff} ({percent:.1f}%) - Alert!")
    elif diff < 0:
        print(f"Cost DECREASED by ${abs(diff)} ({abs(percent):.1f}%) - Good saving!")
    else:
        print("Cost is same as last month")
    return diff

def department_cost(total_spent):
    print("-------------------------")
    print("--- Department-wise Cost ---")
    departments = {"Engineering": 0.50, "Data": 0.30, "Marketing": 0.20}
    for dept, share in departments.items():
        cost = total_spent * share
        print(f"{dept}: ${cost:.1f} ({share*100:.0f}%)")
    highest = max(departments, key=departments.get)
    print(f"Highest Spending Department: {highest}")
    return departments

def main():
    services = {"EC2": 450, "S3": 200, "RDS": 350}
    service_budgets = {"EC2": 400, "S3": 300, "RDS": 300}
    budget = 1000
    total_spent = 0
    today = date.today()

    print(f"=== FinOps Cost Alert - {today} ===")
    print("--- Service Wise Cost ---")
    for service, cost in services.items():
        print(f"{service}: ${cost} / Budget: ${service_budgets[service]}")
        print(check_budget(cost, service_budgets[service]))
        total_spent += cost

    print("-------------------------")
    print(f"Total Spent: ${total_spent} / Budget: ${budget}")
    status = check_budget(total_spent, budget)
    print(status)

    daily_average = total_spent / 10
    forecasted_total = daily_average * 30
    print("-------------------------")
    print(f"Daily Average: ${daily_average:.1f}")
    print(f"Forecasted Month-End Total: ${forecasted_total:.1f}")
    forecast_msg = f"ALERT: Forecast ${forecasted_total:.1f} will EXCEED budget ${budget}!" if forecasted_total > budget else f"GOOD: Forecast ${forecasted_total:.1f} is within budget ${budget}"
    print(forecast_msg)

    most_expensive = max(services, key=services.get)
    print("-------------------------")
    print(f"Most Expensive Service: {most_expensive} - ${services[most_expensive]}")
    print("--- Savings Suggestions ---")
    if most_expensive == "EC2":
        print("1. Stop EC2 instances at night / weekends")
        print("2. Use Reserved Instances for EC2 - save up to 40%")
        print("3. Right-size EC2 - check if instance is too big")
    elif most_expensive == "RDS":
        print("1. Stop RDS when not in use")
        print("2. Use Reserved RDS instances")
    else:
        print("1. Delete old S3 versions and unused buckets")
        print("2. Move old files to S3 Glacier")

    print("-------------------------")
    print("--- Cost Visual Chart ---")
    for service, cost in services.items():
        print(f"{service:5} | {'#' * int(cost / 20)} ${cost}")

    possible_saving = services[most_expensive] * 0.20
    new_total = total_spent - possible_saving
    print("-------------------------")
    print(f"If we save 20% on {most_expensive}, we save: ${possible_saving:.1f}")
    print(f"New Total would be: ${new_total:.1f} / Budget: ${budget}")
    print(check_budget(new_total, budget))

    percent_used = (total_spent / budget) * 100
    if percent_used < 70:
        health_score, health_status = 90, "EXCELLENT"
    elif percent_used < 90:
        health_score, health_status = 70, "GOOD"
    elif percent_used < 100:
        health_score, health_status = 50, "WARNING"
    else:
        health_score, health_status = 30, "POOR"
    print("-------------------------")
    print(f"Cost Health Score: {health_score}/100 - {health_status}")

    compare_months(total_spent)
    department_cost(total_spent)

    with open("cost_report.txt", "w") as file:
        file.write(f"=== FinOps Cost Report - {today} ===\n")
        for service, cost in services.items():
            file.write(f"{service}: ${cost} / Budget: ${service_budgets[service]}\n")
        file.write(f"Total Spent: ${total_spent} / Budget: ${budget}\n")
        file.write(f"Status: {status}\n")
        file.write(f"Forecasted Total: ${forecasted_total:.1f}\n{forecast_msg}\n")
        file.write(f"Most Expensive: {most_expensive} - ${services[most_expensive]}\n")
        file.write(f"Possible Saving: ${possible_saving:.1f}\n")
        file.write(f"Health Score: {health_score}/100 - {health_status}\n")

    with open("alert_history.txt", "a") as history:
        history.write(f"{today} | Total: ${total_spent} | {status} | Health: {health_score}/100\n")

    print("Report saved to cost_report.txt")
    print("Alert saved to alert_history.txt")
    print("=== Project Completed Successfully ===")

if __name__ == "__main__":
    main()

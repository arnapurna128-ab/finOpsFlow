# Day 3 - Multi-Service Cost Tracking

def check_budget(spent, budget):
    percent_used = (spent / budget) * 100

    if percent_used >= 100:
        return f"CRITICAL: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    elif percent_used >= 80:
        return f"WARNING: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    else:
        return f"SAFE: Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"

# Day 3 - Track multiple services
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

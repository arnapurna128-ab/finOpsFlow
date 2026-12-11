# Day 2 - Cost Alert with Warning Levels

def check_budget(spent, budget):
    percent_used = (spent / budget) * 100

    if percent_used >= 100:
        return f"CRITICAL: You crossed budget! Used {percent_used:.1f}% - Spent {spent} / Budget {budget}"
    elif percent_used >= 80:
        return f"WARNING: You used {percent_used:.1f}% of budget. Almost over! Spent {spent} / Budget {budget}"
    else:
        return f"SAFE: You used {percent_used:.1f}% of budget. Spent {spent} / Budget {budget}"

# Test Examples
print(check_budget(500, 1000))
print(check_budget(850, 1000))
print(check_budget(1200, 1000))

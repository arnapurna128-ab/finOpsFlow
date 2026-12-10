# Cost Alert Feature for FinOpsFlow
# Alerts when cloud cost goes over budget

def check_cost_alert(current_cost, budget_limit):
    if current_cost > budget_limit:
        print(f"ALERT! Cost {current_cost} exceeded budget {budget_limit}")
        return True
    else:
        print(f"OK. Cost {current_cost} is within budget {budget_limit}")
        return False

# Example test
check_cost_alert(950, 1000)
check_cost_alert(1200, 1000)

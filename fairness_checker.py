
# AI Fairness Checker
# Beginner project exploring fairness in AI decisions

def check_fairness(decisions):
    approved = {}

    for group, results in decisions.items():
        total = len(results)
        approval_rate = (sum(results) / total) * 100
        approved[group] = approval_rate

    print("AI FAIRNESS REPORT")
    print("------------------")

    for group, rate in approved.items():
        print(f"{group}: {rate:.1f}% approval rate")

    difference = max(approved.values()) - min(approved.values())

    print(f"\nApproval rate difference: {difference:.1f}%")

    if difference > 10:
        print("Warning: Possible unfairness detected.")
    else:
        print("No large difference detected.")

    print("Further investigation is needed.")


# Example data (1 = approved, 0 = rejected)
sample_decisions = {
    "Group A": [1, 1, 1, 0, 1],
    "Group B": [1, 0, 0, 0, 1]
}

check_fairness(sample_decisions)

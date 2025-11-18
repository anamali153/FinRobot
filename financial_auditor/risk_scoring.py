def risk_score(r):
    score = 100

    # Debt ratio risk
    if r["Debt Ratio"] > 0.6:
        score -= 30
    elif r["Debt Ratio"] > 0.4:
        score -= 15

    # Profit margin risk
    if r["Profit Margin"] < 0.1:
        score -= 20

    # Return on Assets (ROA)
    if r["Return on Assets (ROA)"] < 0.05:
        score -= 15

    # Equity ratio
    if r["Equity Ratio"] < 0.4:
        score -= 10

    return max(score, 0)


def auditing_red_flags(r):
    flags = []

    if r["Debt Ratio"] > 0.7:
        flags.append("⚠️ Extremely high debt risk.")
    if r["Profit Margin"] < 0.05:
        flags.append("⚠️ Very low profit margin.")
    if r["Return on Assets (ROA)"] < 0.03:
        flags.append("⚠️ Very low return on assets.")
    if r["Equity Ratio"] < 0.3:
        flags.append("⚠️ Weak equity position.")

    if not flags:
        flags.append("✅ No major red flags detected.")

    return flags

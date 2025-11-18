from financial_auditor.ratios import calc_financial_ratios
from financial_auditor.risk_scoring import risk_score, auditing_red_flags

def generate_report(balance, income):
    ratios = calc_financial_ratios(balance, income)
    score = risk_score(ratios)
    flags = auditing_red_flags(ratios)

    report = f"""
    === FINANCIAL AUDIT & RISK REPORT ===

    RISK SCORE: {score}/100

    FINANCIAL RATIOS:
      - Debt Ratio: {ratios['Debt Ratio']:.2f}
      - Profit Margin: {ratios['Profit Margin']:.2f}
      - ROA: {ratios['Return on Assets (ROA)']:.2f}
      - Equity Ratio: {ratios['Equity Ratio']:.2f}

    RED FLAGS:
    """

    for f in flags:
        report += f"\n - {f}"

    return report

import pandas as pd
from financial_auditor.auditor_agent import generate_report

def run_full_audit():
    # Synthetic sample data
    income_statement = pd.DataFrame({
        "Item": ["Revenue", "COGS", "Operating Expenses", "Net Profit"],
        "Amount": [200000, 120000, 30000, 50000]
    })

    balance_sheet = pd.DataFrame({
        "Item": ["Total Assets", "Total Liabilities", "Equity"],
        "Amount": [300000, 150000, 150000]
    })

    report = generate_report(balance_sheet, income_statement)
    print(report)

if __name__ == "__main__":
    run_full_audit()

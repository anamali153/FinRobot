import pandas as pd

def calc_financial_ratios(balance, income):
    assets = balance.loc[balance["Item"]=="Total Assets", "Amount"].values[0]
    liabilities = balance.loc[balance["Item"]=="Total Liabilities", "Amount"].values[0]
    revenue = income.loc[income["Item"]=="Revenue", "Amount"].values[0]
    net_profit = income.loc[income["Item"]=="Net Profit", "Amount"].values[0]

    ratios = {
        "Debt Ratio": liabilities / assets,
        "Profit Margin": net_profit / revenue,
        "Return on Assets (ROA)": net_profit / assets,
        "Equity Ratio": (assets - liabilities) / assets,
    }
    return ratios

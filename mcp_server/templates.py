def llm_stock_prompt(symbol, metrics, period):
    return f"""
    You are a financial analyst. Analyze the stock performance of {symbol} over the last {period}.
    Use the following metrics:
    {metrics}

    Include:
    - Performance summary
    - Trend interpretation
    - Risk and volatility overview
    - Investor sentiment hints
    """

def formatted_report(symbol, period, metrics, summary):
    report = f"""
    === STOCK ANALYSIS REPORT ===
    Symbol: {symbol}
    Period: {period}

    --- Metrics ---
    """
    for k, v in metrics.items():
        report += f"{k:25}: {v}\n"

    report += "\n--- AI Summary ---\n"
    report += summary
    return report

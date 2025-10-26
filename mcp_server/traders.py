def generate_trade_signal(metrics):
    rsi = metrics.get("Latest RSI", 50)
    total_return = metrics.get("Total Return (%)", 0)
    
    if rsi < 35 and total_return < 0:
        return "BUY (undervalued, possible rebound)"
    elif 35 <= rsi <= 65:
        return "HOLD (neutral momentum)"
    elif rsi > 70:
        return "SELL (overbought signal)"
    else:
        return "HOLD"

def append_signal_to_report(metrics, summary):
    signal = generate_trade_signal(metrics)
    return summary + f"\n\n💡 Suggested Action: {signal}"

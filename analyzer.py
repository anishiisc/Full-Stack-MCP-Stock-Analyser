# analyzer.py
import os
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt

def get_stock_data(symbol: str, period: str = "3mo"):
    data = yf.download(symbol, period=period, progress=False, auto_adjust=True)
    if data.empty:
        raise ValueError(f"No data found for symbol '{symbol}'. Check ticker or internet.")
    return data

def compute_rsi(series: pd.Series, period: int = 14):
    delta = series.diff()
    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)
    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()
    rs = avg_gain / (avg_loss.replace(0, np.nan))
    rsi = 100 - (100 / (1 + rs))
    return rsi.fillna(50)

def calculate_metrics(data: pd.DataFrame):
    data = data.copy()
    data['Returns'] = data['Close'].pct_change()
    data['SMA_20'] = data['Close'].rolling(20).mean()
    data['Volatility'] = data['Returns'].rolling(20).std()
    data['RSI'] = compute_rsi(data['Close'])

    first, last = data['Close'].iloc[0], data['Close'].iloc[-1]
    metrics = {
        "Average Close": round(data['Close'].mean(), 2),
        "Total Return (%)": round((last - first) / first * 100, 2),
        "Annualized Volatility": round(np.std(data['Returns'].dropna()) * np.sqrt(252), 3),
        "Max Close": round(data['Close'].max(), 2),
        "Min Close": round(data['Close'].min(), 2),
        "Latest RSI": round(data['RSI'].iloc[-1], 2),
    }
    return metrics, data

def generate_plot(data: pd.DataFrame, symbol: str):
    os.makedirs("reports", exist_ok=True)
    plt.figure(figsize=(10, 5))
    plt.plot(data['Close'], label='Close')
    if 'SMA_20' in data:
        plt.plot(data['SMA_20'], label='20-day SMA', linestyle='--')
    plt.title(f"{symbol} Stock Price")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    filename = f"reports/{symbol}_{datetime.now().strftime('%Y%m%d')}.png"
    plt.savefig(filename)
    plt.close()
    return filename


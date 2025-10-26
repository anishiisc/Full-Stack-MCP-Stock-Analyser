import os
from dotenv import load_dotenv
from analyzer import get_stock_data, calculate_metrics, generate_plot
from llm_reporter import summarize_report

load_dotenv()

def main():
    symbol = input("Enter stock symbol (e.g., RELIANCE.NS): ") or os.getenv("DEFAULT_STOCK")
    period = input("Enter period (e.g., 3mo, 1y): ") or os.getenv("DEFAULT_PERIOD")

    print(f"\nFetching data for {symbol} ({period})...\n")
    data = get_stock_data(symbol, period)
    metrics, data = calculate_metrics(data)
    plot_path = generate_plot(data, symbol)

    print("Key Metrics:\n")
    for k, v in metrics.items():
        print(f"{k:25}: {v}")

    print("\nGenerating LLM-based summary...\n")
    summary = summarize_report(symbol, metrics, period)
    print(summary)

    with open(f"reports/{symbol}_report.txt", "w") as f:
        f.write("=== Stock Analysis Report ===\n\n")
        for k, v in metrics.items():
            f.write(f"{k}: {v}\n")
        f.write("\n=== AI Summary ===\n")
        f.write(summary)
        f.write(f"\n\nChart saved to: {plot_path}\n")

    print(f"\nReport saved in 'reports/{symbol}_report.txt'\n")

if __name__ == "__main__":
    main()

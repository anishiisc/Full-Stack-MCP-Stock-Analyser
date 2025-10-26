# mcp_server/server.py
import os
from fastapi import FastAPI, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from analyzer import get_stock_data, calculate_metrics, generate_plot
from llm_reporter import summarize_report
from mcp_server.mcp_params import get_config
from mcp_server.templates import formatted_report
from mcp_server.traders import append_signal_to_report
from report_pdf import build_pdf_report

CONFIG = get_config()

app = FastAPI(
    title="MCP Stock Analyzer Server",
    description="Provides stock analysis via HTTP endpoints",
    version="1.2.0",
)

# CORS for your Next.js dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/analyze_stock")
async def analyze_stock(
    symbol: str = Query(default=CONFIG["DEFAULT_STOCK"]),
    period: str = Query(default=CONFIG["DEFAULT_PERIOD"])
):
    data = get_stock_data(symbol, period)
    metrics, data = calculate_metrics(data)
    chart_path = generate_plot(data, symbol)
    summary = summarize_report(symbol, metrics, period)
    summary_with_signal = append_signal_to_report(metrics, summary)
    report_text = formatted_report(symbol, period, metrics, summary_with_signal)

    return {
        "status": "success",
        "data": {
            "symbol": symbol,
            "period": period,
            "metrics": metrics,
            "ai_summary": summary_with_signal,
            "chart_path": chart_path,
            "report_text": report_text
        }
    }

@app.get("/download_report", response_class=Response)
async def download_report(
    symbol: str = Query(default=CONFIG["DEFAULT_STOCK"]),
    period: str = Query(default=CONFIG["DEFAULT_PERIOD"])
):
    """
    Returns a formatted PDF containing metrics, AI summary, and chart.
    """
    data = get_stock_data(symbol, period)
    metrics, data = calculate_metrics(data)
    chart_path = generate_plot(data, symbol)
    summary = summarize_report(symbol, metrics, period)
    summary_with_signal = append_signal_to_report(metrics, summary)
    pdf_path = build_pdf_report(symbol, period, metrics, summary_with_signal, chart_path)

    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()

    filename = os.path.basename(pdf_path)
    headers = {"Content-Disposition": f'attachment; filename="{filename}"'}
    return Response(content=pdf_bytes, media_type="application/pdf", headers=headers)

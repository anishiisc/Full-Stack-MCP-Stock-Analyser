"use client";

import { useState } from "react";

const TEST_STOCKS = ["RELIANCE.NS","TCS.NS","INFY.NS","HDFCBANK.NS","SBIN.NS"];
const PERIODS = ["3mo","6mo","1y","5y"];
const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://127.0.0.1:8000";

type Metrics = Record<string, string | number>;

export default function AnalyzerForm() {
  const [symbol, setSymbol] = useState(TEST_STOCKS[0]);
  const [period, setPeriod] = useState(PERIODS[0]);
  const [loading, setLoading] = useState(false);
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [summary, setSummary] = useState<string>("");
  const [chartPath, setChartPath] = useState<string>("");

  const analyze = async () => {
    setLoading(true);
    setMetrics(null);
    setSummary("");
    setChartPath("");
    try {
      const url = `${API_BASE}/analyze_stock?symbol=${encodeURIComponent(symbol)}&period=${encodeURIComponent(period)}`;
      const res = await fetch(url);
      const json = await res.json();
      if (json.status === "success") {
        setMetrics(json.data.metrics);
        setSummary(json.data.ai_summary);
        setChartPath(json.data.chart_path);
      } else {
        alert(json.message || "Analysis failed");
      }
    } catch (e: any) {
      alert(e.message);
    } finally {
      setLoading(false);
    }
  };

  const downloadPdf = async () => {
    try {
      const url = `${API_BASE}/download_report?symbol=${encodeURIComponent(symbol)}&period=${encodeURIComponent(period)}`;
      const res = await fetch(url);
      if (!res.ok) {
        throw new Error("Failed to download report");
      }
      const blob = await res.blob();
      const link = document.createElement("a");
      const filename = `${symbol}_${period}.pdf`;
      link.href = URL.createObjectURL(blob);
      link.download = filename;
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (e: any) {
      alert(e.message);
    }
  };

  return (
    <div className="max-w-3xl mx-auto p-6 bg-white rounded-2xl shadow">
      <h1 className="text-2xl font-bold mb-1">Stock Analyzer using MCP Server</h1>
      <p className="text-sm text-slate-600 mb-6">
        AI-powered stock insights (Yahoo Finance + GPT-4o-mini)
      </p>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        <div>
          <label className="block text-sm font-medium mb-1">Test Stock</label>
          <select
            value={symbol}
            onChange={(e) => setSymbol(e.target.value)}
            className="w-full border rounded-lg px-3 py-2"
          >
            {TEST_STOCKS.map((s) => (
              <option key={s} value={s}>{s}</option>
            ))}
          </select>
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Period</label>
          <select
            value={period}
            onChange={(e) => setPeriod(e.target.value)}
            className="w-full border rounded-lg px-3 py-2"
          >
            {PERIODS.map((p) => (
              <option key={p} value={p}>{p}</option>
            ))}
          </select>
        </div>
        <div className="flex items-end gap-2">
          <button
            onClick={analyze}
            disabled={loading}
            className="flex-1 bg-blue-600 text-white rounded-lg px-4 py-2 hover:bg-blue-700 disabled:opacity-60"
          >
            {loading ? "Analyzing..." : "Analyze"}
          </button>
          <button
            onClick={downloadPdf}
            className="bg-slate-800 text-white rounded-lg px-4 py-2 hover:bg-slate-900"
          >
            Download PDF
          </button>
        </div>
      </div>

      {metrics && (
        <div className="mb-6">
          <h2 className="text-lg font-semibold mb-2">Key Metrics</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {Object.entries(metrics).map(([k, v]) => (
              <div key={k} className="border rounded-lg p-3">
                <div className="text-xs uppercase text-slate-500">{k}</div>
                <div className="text-base font-medium">{String(v)}</div>
              </div>
            ))}
          </div>
        </div>
      )}

      {summary && (
        <div className="mb-6">
          <h2 className="text-lg font-semibold mb-2">AI Summary</h2>
          <pre className="whitespace-pre-wrap bg-slate-50 p-3 rounded-lg border text-sm">
            {summary}
          </pre>
        </div>
      )}

      {chartPath && (
        <div className="mb-2">
          <h2 className="text-lg font-semibold mb-2">Chart</h2>
          <p className="text-sm text-slate-600 mb-2">
            Saved on server at: <code>{chartPath}</code>
          </p>
          {/* Optional: You could also serve charts via /static if you want to display the image directly */}
        </div>
      )}
    </div>
  );
}

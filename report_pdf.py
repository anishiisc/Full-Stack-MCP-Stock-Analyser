# report_pdf.py
import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors

def build_pdf_report(symbol: str, period: str, metrics: dict, summary: str, chart_path: str) -> str:
    os.makedirs("reports", exist_ok=True)
    pdf_path = f"reports/{symbol}_{period}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    doc = SimpleDocTemplate(pdf_path, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    content = []

    # Header
    title_style = styles["Title"]
    title = Paragraph("Stock Analyzer using MCP Server", title_style)
    content.append(title)
    content.append(Spacer(1, 0.2 * inch))

    # Meta
    meta = Paragraph(f"<b>Symbol:</b> {symbol} &nbsp;&nbsp;&nbsp; <b>Period:</b> {period}", styles["Normal"])
    content.append(meta)
    content.append(Spacer(1, 0.2 * inch))

    # Metrics table
    table_data = [["Metric", "Value"]] + [[k, str(v)] for k, v in metrics.items()]
    table = Table(table_data, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
    ]))
    content.append(table)
    content.append(Spacer(1, 0.25 * inch))

    # Summary
    content.append(Paragraph("<b>AI Summary</b>", styles["Heading3"]))
    for para in summary.split("\n"):
        content.append(Paragraph(para.strip(), styles["BodyText"]))
    content.append(Spacer(1, 0.25 * inch))

    # Chart (optional)
    if chart_path and os.path.exists(chart_path):
        content.append(Paragraph("<b>Price Chart</b>", styles["Heading3"]))
        content.append(Spacer(1, 0.1 * inch))
        content.append(Image(chart_path, width=6.5 * inch, height=3.2 * inch))
        content.append(Spacer(1, 0.2 * inch))

    # Footer-ish
    gen = Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Italic"])
    content.append(gen)

    doc.build(content)
    return pdf_path

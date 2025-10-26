import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_report(symbol, metrics, period, notes=""):
    summary_prompt = f"""
    Provide a professional stock analysis summary for {symbol} for the last {period}.
    Key metrics are:
    {metrics}
    
    Include insights on:
    - Price trends
    - Volatility and risk
    - RSI interpretation
    - Possible investor sentiment
    {notes}
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": summary_prompt}]
    )
    return response.choices[0].message.content.strip()

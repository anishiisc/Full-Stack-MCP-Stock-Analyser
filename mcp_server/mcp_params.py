import os
from dotenv import load_dotenv

load_dotenv()

CONFIG = {
    "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
    "DEFAULT_STOCK": os.getenv("DEFAULT_STOCK", "RELIANCE.NS"),
    "DEFAULT_PERIOD": os.getenv("DEFAULT_PERIOD", "3mo"),
    "SUPPORTED_PERIODS": ["1mo", "3mo", "6mo", "1y"],
}

def get_config():
    return CONFIG

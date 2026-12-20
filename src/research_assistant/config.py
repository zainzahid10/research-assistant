import os
from dotenv import load_dotenv

load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL = os.getenv("MODEL", "openai/gpt-oss-20b")

if not GROQ_API_KEY:
    raise ValueError("Key not found")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY nahi mili. .env check karein.")
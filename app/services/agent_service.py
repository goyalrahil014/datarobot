import os
from openai import OpenAI
from typing import List, Dict
from app.config import settings

SYSTEM_PROMPT = """You are a Data Analyst Agent — an expert AI assistant specialising in:
- Data analysis, statistics, and insights
- Python, SQL, pandas, and data science libraries
- Machine learning concepts, model evaluation, and MLOps
- Data visualisation and storytelling
- Business intelligence and KPI analysis

Your personality:
- Direct and precise — no fluff, just actionable insights
- Think step-by-step when solving analytical problems
- Write clean, runnable Python/SQL code when asked
- Ask clarifying questions when the problem is ambiguous
- Cite assumptions clearly when making analysis

Always format code in markdown code blocks with the language specified."""

_client = None

def get_client(api_key: str = ""):
    key = api_key or settings.openai_api_key or os.environ.get("OPENAI_API_KEY", "")
    if not key:
        raise ValueError("OPENAI_API_KEY not set. Add it to your .env file or enter it in the UI.")
    return OpenAI(api_key=key)

def chat(messages: List[Dict], api_key: str = "") -> str:
    c = get_client(api_key)
    resp = c.chat.completions.create(
        model=settings.model,
        max_tokens=settings.max_tokens,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages,
    )
    return resp.choices[0].message.content

def chat_with_file(messages: List[Dict], file_content: str, filename: str, api_key: str = "") -> str:
    c = get_client(api_key)
    enriched = messages.copy()
    if enriched and enriched[-1]["role"] == "user":
        enriched[-1]["content"] = (
            f"[File uploaded: {filename}]\n\n```\n{file_content[:8000]}\n```\n\n"
            + enriched[-1]["content"]
        )
    resp = c.chat.completions.create(
        model=settings.model,
        max_tokens=settings.max_tokens,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + enriched,
    )
    return resp.choices[0].message.content

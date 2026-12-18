"""
LLM-powered weekly KPI summarizer using Google Gemini.
Get a free API key at https://aistudio.google.com/apikey
"""
import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def load_prompt(path="../prompts/weekly_summary.txt"):
    with open(path) as f:
        return f.read()

def summarize_kpis(kpi_data: dict) -> str:
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = load_prompt().format(kpi_json=json.dumps(kpi_data, indent=2))
    response = model.generate_content(prompt)
    return response.text

def validate_output(text: str) -> bool:
    """Guardrail: must contain required sections."""
    required = ["Summary", "Key Wins", "Concerns"]
    return all(r in text for r in required)

if __name__ == "__main__":
    sample = {
        "revenue": 185000,
        "revenue_vs_last_week": "+8.4%",
        "conversions": 1240,
        "top_channel": "Instagram",
        "underperforming_channel": "LinkedIn",
    }
    output = summarize_kpis(sample)
    print(output)
    print("\nValid format:", validate_output(output))

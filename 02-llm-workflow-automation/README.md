# LLM-Assisted Workflow Automation

Automates repetitive analytics tasks (summarization, QA checks, report drafting) by integrating a Large Language Model into Python workflows.

## Tech Stack
- Python
- Google Gemini API (free tier) — swap for Hugging Face / Ollama if preferred
- Prompt templates with validation layer

## Use Cases Demonstrated
1. **Weekly report drafting** — takes raw KPI JSON, returns a markdown summary
2. **Data QA assistant** — checks column descriptions against data samples for mismatches
3. **Insight explanation** — turns chart data into one-paragraph commentary

## How to Run
```bash
pip install -r ../requirements.txt
export GOOGLE_API_KEY="your_free_key_from_aistudio.google.com"
python python/llm_summarizer.py
```

## Notes
- Uses free Google Gemini API tier (15 req/min, no credit card)
- Prompts live in `prompts/` as plain text, versioned with Git
- Validation layer ensures outputs match expected schema

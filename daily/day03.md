# Day 3: Open and Closed Models: Groq, Ollama and the LangChain Ecosystem

## Model Comparison

| Model | Provider | Prompt | Time (s) | Quality (1-5) | Notes |
|---|---|---|---|---|---|
| `openai/gpt-oss-120b` | Groq (Cloud) | Prompt 1 (GenAI one-liner) | 0.65 | 5/5 | Accurate, crisp definition |
| `openai/gpt-oss-120b` | Groq (Cloud) | Prompt 2 (Chatbot vs Agent) | 0.34 | 5/5 | Clear distinction and autonomy framing |
| `openai/gpt-oss-120b` | Groq (Cloud) | Prompt 3 (venv benefits) | 0.32 | 5/5 | Well-structured, mentions lockfiles & CI |
| `openai/gpt-oss-20b` | Groq (Cloud) | Prompt 1 (GenAI one-liner) | 0.54 | 5/5 | Concise and accurate |
| `openai/gpt-oss-20b` | Groq (Cloud) | Prompt 2 (Chatbot vs Agent) | 0.68 | 5/5 | Slightly tighter phrasing than 120b |
| `openai/gpt-oss-20b` | Groq (Cloud) | Prompt 3 (venv benefits) | 0.51 | 5/5 | Clean bullets, great developer clarity |
| `llama3.2` | Ollama (Local) | Prompt 1-3 | TBD | TBD | Pulled; slower cold-start/inference on laptop |

## Chosen Model for StudyBuddy
- **Choice:** `openai/gpt-oss-20b` via Groq (`LLM_PROVIDER=groq`), with `llama3.2` via Ollama as a local fallback.
- **Why:** Fast sub-second cloud responses with zero local RAM/thermal load, while `get_llm()` reads `LLM_PROVIDER` from `.env`.
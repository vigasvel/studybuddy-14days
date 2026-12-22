# Day 2: Set Up and Make Your First LLM Call

## Setup
- Created and activated `.venv` and installed `langchain`, `langchain-groq`, and `python-dotenv`.
- Added `studybuddy/llm.py` with `get_llm()` backed by Groq.
- Configured `.env` locally (ignored via `.gitignore`) and committed `.env.example`.

## System Message Comparison
- **Patient Teacher:** Used simple, beginner-friendly bullets and a conversational analogy.
- **Strict Examiner:** Used concise, formal terminology ("neural network", "corpora", "NLP tasks").
- **Cricket Friend:** Mapped training data, token prediction, and prompting onto cricket roles and innings.

## Temperature Comparison (Cricket Friend)
- **temperature=0.0:** Framed the model as a cricket squad reading the bowler and bowling out the best reply.
- **temperature=1.0:** Shifted the metaphor to a batsman reading scorecards and swinging for the best reply.
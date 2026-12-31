# Day 11: Build a RAG Chatbot With Sources (StudyBuddy v0.2)

## Architecture
- Added `studybuddy/rag.py` with `rag_chain`, `build_rag_chain()`, `format_docs()`, and `ask_with_sources()`.
- Added **Ask my notes** mode to `app.py` with a `Sources` expander showing file path, page number, and snippet.

## Evaluation Log
- Answerable (5 questions): [paste whether each cited a real source/page and stayed grounded]
- Unanswerable (2 questions): [paste whether both returned "I don't know from these notes."]
- Prompt / chunk adjustments: [note any edits made after the first run]

# Day 13: Building Your First AI Agent in n8n (StudyBuddy v0.3)

## Core Concepts
- **Basic LLM Chain vs AI Agent:** A Basic LLM Chain runs a fixed sequence of steps every time. An AI Agent uses a Chat Model to decide which tools to call, reads the tool output, and loops until it can answer.
- **Three sub-nodes of an n8n AI Agent:**
  - **Chat Model (brain):** Google Gemini Chat Model (`models/gemini-3.5-flash-lite`) via n8n's credential manager.
  - **Memory:** Simple Memory (Window Buffer, context window length 5, session ID from Chat Trigger).
  - **Tools (hands):** Wikipedia and Calculator.
- **System Message:** Defines StudyBuddy's persona (friendly, concise, under 150 words, ends with one check-your-understanding question) and rules for when to call each tool.

## Workflow & 4-Turn Test Log
- Workflow file: `n8n/day13-studybuddy-agent.json` (`When chat message received` -> `AI Agent` with Google Gemini Chat Model, Simple Memory, Wikipedia, Calculator).
- Verified green execution on `http://localhost:5678` (Turn 4 completed in 5.408s, 1,718 tokens, reading/writing `Simple Memory` with `2 items total` and ending with a check-your-understanding question).
- Turn 1 (`"Hi! Today I am studying attention mechanisms."`): Stored topic in Simple Memory.
- Turn 2 (`"Who introduced the Transformer paper and when?"`): Answered using Wikipedia/context.
- Turn 3 (`"If an attention matrix is 512 by 512, how many cells is that?"`): Math check using Calculator tool.
- Turn 4 (`"What topic did I say I am studying today?"`): Recalled prior session context from Simple Memory.

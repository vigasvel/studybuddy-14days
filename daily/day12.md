# Day 12: Introduction to n8n

## Core Concepts
- **Triggers vs. Action nodes:** Triggers start execution (Manual, Schedule, Webhook, Chat Trigger); Action nodes fetch data, transform fields, or call models.
- **JSON items & Expressions:** Nodes pass arrays of JSON items (`1 item` per step here); expressions like `{{ $json.title }}`, `{{ $json.extract.slice(0, 800) }}`, and `{{ $now.toFormat('yyyy-MM-dd') }}` pull and format upstream values.
- **Credentials & LangChain mapping:** API keys stay inside n8n's credential manager instead of inside node parameters; Root nodes (`Basic LLM Chain`) connect to sub-nodes (`Google Gemini Chat Model`).

## Workflow
- File: `n8n/day12-intro-workflow.json` (`When clicking 'Execute workflow'` -> `HTTP Request` -> `Edit Fields` -> `Basic LLM Chain` with `Google Gemini Chat Model` using `models/gemini-3.5-flash-lite`).
- Verified green execution across all nodes on `http://localhost:5678` using the Wikipedia Transformer summary endpoint.

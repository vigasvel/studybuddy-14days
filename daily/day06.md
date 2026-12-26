# Day 6: A Chatbot That Remembers

## What I Built
- Added `studybuddy/chat.py` with `STUDYBUDDY_SYSTEM_PROMPT`, `create_history()`, `trim_history()`, and `chat(history, user_text)`.
- Configured StudyBuddy's persona to stay friendly, encouraging, and end explanations with a check-your-understanding question.
- Added `day06_chat.py` for interactive testing and trimming experiments.

## Before vs. After Trimming (System + Last 4 Messages)
- **Before trimming:** Remained able to recall earlier details from the session.
- **After `trim4`:** Older turns (such as initial name/exam date if pushed outside the last 4 messages) dropped out of context, showing how sliding-window trimming trades recall for lower token usage.
# Day 5: Structured Output: Flashcards and Quizzes

## What I Built
- Added `studybuddy/schemas.py` with Pydantic models: `Flashcard`, `FlashcardSet`, `QuizQuestion`, and `QuizSet` (including `min_length=4`, `max_length=4`, and `0 <= correct_index <= 3`).
- Updated `studybuddy/chains.py` with `make_flashcards(topic)` and `make_quiz(topic)` using `.with_structured_output(..., method="json_mode")` and list-to-object normalization.
- Added `day05_quiz.py` to generate 5 flashcards, validate quiz bounds in code, and run a scored terminal quiz.

## Debugging & Validation Notes
- First run hit a Groq 400 tool-call error because the model lowercased `QuizSet` to `quizSet`.
- Switching to `method="json_mode"` returned a raw JSON list instead of a `FlashcardSet` dict on the next run, so I normalized list outputs before Pydantic validation.
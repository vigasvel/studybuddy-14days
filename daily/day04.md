# Day 4: Prompt Templates and Your First Chain

## Workflow vs. Agent
In a workflow, the developer defines the exact sequence of steps in code; in an agent, the model decides which steps or tools to use next.

## Two-Step Chain (`study_chain`)
`{level, topic}` -> `explain_prompt` -> `llm` -> `StrOutputParser` -> `{"text": ...}` -> `points_prompt` -> `llm` -> `StrOutputParser`

## `.batch()` Output
(Paste the output of `day04_test.py` here.)
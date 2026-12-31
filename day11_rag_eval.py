from studybuddy.rag import ask_with_sources

answerable = [
    "What is the difference between a process and a thread?",
    "How do threads share memory inside a process?",
    "Why do concurrent programs use locks or semaphores?",
    "What happens when processes do not share an address space?",
    "How do race conditions relate to shared resources?",
]

unanswerable = [
    "What is the exact deadline for filing income tax returns?",
    "How many grams of starter are needed for sourdough fermentation?",
]

print("=== ANSWERABLE QUESTIONS ===")
for q in answerable:
    res = ask_with_sources(q)
    src_summary = ", ".join(f"{s['source']} p.{s['page']}" for s in res["sources"])
    print(f"\nQ: {q}\nSources: {src_summary}\nA: {res['answer']}")

print("\n=== UNANSWERABLE QUESTIONS ===")
for q in unanswerable:
    res = ask_with_sources(q)
    print(f"\nQ: {q}\nA: {res['answer']}")

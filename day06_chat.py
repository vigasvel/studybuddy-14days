from studybuddy.chat import chat, create_history, trim_history

print("=== Mode A: Full History (Memory Test) ===")
print("Tip: Share your name & exam date, chat about another topic, then ask what it remembers.")
print("Type 'trim4' to switch to system + last 4 messages, or 'quit' to exit.\n")

history = create_history()
keep_last = 50

while True:
    user_text = input("You: ").strip()
    if not user_text:
        continue
    if user_text.lower() in {"quit", "exit"}:
        break
    if user_text.lower() == "trim4":
        keep_last = 4
        history = trim_history(history, keep_last_messages=keep_last)
        print(f"[Trimmed history to SystemMessage + last {keep_last} messages]\n")
        continue

    reply, history = chat(history, user_text, keep_last_messages=keep_last)
    print(f"StudyBuddy: {reply}\n")
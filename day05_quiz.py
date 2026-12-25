from studybuddy.chains import make_flashcards, make_quiz

topic = "prompt templates"

print(f"=== 5 Flashcards: {topic} ===\n")
flashcards = make_flashcards(topic, count=5)
for i, card in enumerate(flashcards.cards, 1):
    print(f"{i}. Q: {card.question}")
    print(f"   A: {card.answer}\n")

print(f"=== Terminal Quiz: {topic} ===\n")
quiz = make_quiz(topic, count=3)
score = 0

for i, q in enumerate(quiz.questions, 1):
    if len(q.options) != 4 or not (0 <= q.correct_index <= 3):
        raise ValueError(f"Invalid quiz question generated at index {i}: {q}")

    print(f"Q{i}: {q.question}")
    for idx, opt in enumerate(q.options):
        print(f"  {idx}) {opt}")

    while True:
        choice = input("Your answer (0-3): ").strip()
        if choice in {"0", "1", "2", "3"}:
            user_idx = int(choice)
            break
        print("Please enter a number between 0 and 3.")

    if user_idx == q.correct_index:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong. Correct answer: {q.correct_index}) {q.options[q.correct_index]}\n")

print(f"Final Score: {score}/{len(quiz.questions)}")
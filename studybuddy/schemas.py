from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short, clear question")
    answer: str = Field(description="A concise one-line answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="The study topic")
    cards: list[Flashcard] = Field(description="List of flashcards for the topic")


class QuizQuestion(BaseModel):
    question: str = Field(description="A clear multiple-choice question")
    options: list[str] = Field(
        description="Exactly 4 answer choices",
        min_length=4,
        max_length=4,
    )
    correct_index: int = Field(
        description="Zero-based index (0 to 3) of the correct option",
        ge=0,
        le=3,
    )


class QuizSet(BaseModel):
    topic: str = Field(description="The quiz topic")
    questions: list[QuizQuestion] = Field(
        description="List of multiple-choice quiz questions"
    )
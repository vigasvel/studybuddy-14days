import json
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()
parser = StrOutputParser()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

points_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a concise study assistant who writes crisp revision notes."),
    ("human", "Turn this into 3 short revision bullet points:\n\n{text}"),
])

explain_chain = explain_prompt | llm | parser
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | parser
)


def _extract_json_payload(raw_text: str):
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        lines = [line for line in cleaned.splitlines() if not line.strip().startswith("```")]
        cleaned = "\n".join(lines).strip()
    return json.loads(cleaned)


def make_flashcards(topic: str, count: int = 5) -> FlashcardSet:
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Return ONLY a JSON object (not a top-level array) with keys "
            "'topic' (string) and 'cards' (list of objects with 'question' and 'answer' strings).",
        ),
        ("human", "Make {count} beginner flashcards about {topic}."),
    ])
    raw = (prompt | llm.with_structured_output(FlashcardSet, method="json_mode") | (lambda x: x)).invoke(
        {"topic": topic, "count": count}
    )
    if isinstance(raw, FlashcardSet):
        return raw
    if isinstance(raw, list):
        return FlashcardSet(topic=topic, cards=raw)
    if isinstance(raw, str):
        payload = _extract_json_payload(raw)
        if isinstance(payload, list):
            return FlashcardSet(topic=topic, cards=payload)
        return FlashcardSet.model_validate(payload)
    return FlashcardSet.model_validate(raw)


def make_quiz(topic: str, count: int = 3) -> QuizSet:
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Return ONLY a JSON object (not a top-level array) with keys "
            "'topic' (string) and 'questions' (list of objects with 'question' string, "
            "'options' list of 4 strings, and 'correct_index' integer 0-3).",
        ),
        ("human", "Generate {count} multiple-choice quiz questions about {topic}."),
    ])
    raw = (prompt | llm.with_structured_output(QuizSet, method="json_mode")).invoke(
        {"topic": topic, "count": count}
    )
    if isinstance(raw, QuizSet):
        return raw
    if isinstance(raw, list):
        return QuizSet(topic=topic, questions=raw)
    if isinstance(raw, str):
        payload = _extract_json_payload(raw)
        if isinstance(payload, list):
            return QuizSet(topic=topic, questions=payload)
        return QuizSet.model_validate(payload)
    return QuizSet.model_validate(raw)


summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise for a beginner in 5 bullets:\n\n{text}"
)
summarise_chain = summarise_prompt | get_llm() | StrOutputParser()


def summarise_stuff(text: str, max_chars: int = 8000) -> str:
    return summarise_chain.invoke({"text": text[:max_chars]})


def summarise_map_reduce(docs) -> str:
    non_empty = [d for d in docs if d.page_content and d.page_content.strip()]
    if not non_empty:
        return "No extractable text found in documents to summarise."
    parts = summarise_chain.batch([{"text": d.page_content} for d in non_empty])
    return summarise_chain.invoke({"text": "\n\n".join(parts)})

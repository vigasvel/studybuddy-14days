from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from studybuddy.llm import get_llm

STUDYBUDDY_SYSTEM_PROMPT = (
    "You are StudyBuddy, a friendly and encouraging study helper for students. "
    "Explain concepts clearly and warmly, keep learners motivated, do not invent "
    "facts or claim memory beyond the messages provided, and always end "
    "explanations with one short check-your-understanding question."
)


def create_history(system_prompt: str = STUDYBUDDY_SYSTEM_PROMPT) -> list[BaseMessage]:
    return [SystemMessage(content=system_prompt)]


def trim_history(
    history: list[BaseMessage],
    keep_last_messages: int = 10,
) -> list[BaseMessage]:
    if not history:
        return create_history()

    system_msg = (
        history[0]
        if isinstance(history[0], SystemMessage)
        else SystemMessage(content=STUDYBUDDY_SYSTEM_PROMPT)
    )
    non_system = history[1:] if isinstance(history[0], SystemMessage) else history

    if keep_last_messages <= 0:
        return [system_msg]

    trimmed_tail = non_system[-keep_last_messages:]
    # Avoid starting the tail with an orphaned tool/assistant edge case if needed
    return [system_msg, *trimmed_tail]


def chat(
    history: list[BaseMessage] | None,
    user_text: str,
    keep_last_messages: int = 10,
    llm=None,
) -> tuple[str, list[BaseMessage]]:
    active_llm = llm or get_llm()
    working_history = list(history) if history else create_history()

    working_history.append(HumanMessage(content=user_text))
    response = active_llm.invoke(working_history)

    reply_text = (
        response.content
        if isinstance(response.content, str)
        else str(response.content)
    )
    working_history.append(AIMessage(content=reply_text))

    updated_history = trim_history(working_history, keep_last_messages=keep_last_messages)
    return reply_text, updated_history
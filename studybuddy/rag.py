from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm

RAG_SYSTEM_PROMPT = (
    "Answer only from the context below. If the answer is not in it, "
    "say \"I don't know from these notes.\" End with the sources you used.\n\n"
    "Context:\n{context}"
)

rag_prompt = ChatPromptTemplate.from_messages([
    ("system", RAG_SYSTEM_PROMPT),
    ("human", "{question}"),
])


def format_docs(docs) -> str:
    if not docs:
        return "(no retrieved context)"
    return "\n\n".join(
        f"[{d.metadata.get('source', 'unknown')} p.{d.metadata.get('page', '-')}]\n{d.page_content}"
        for d in docs
    )


def build_rag_chain(k: int = 4, search_type: str = "similarity"):
    retriever = get_retriever(k=k, search_type=search_type)
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | rag_prompt
        | get_llm()
        | StrOutputParser()
    )


rag_chain = build_rag_chain()


def ask_with_sources(question: str, k: int = 4, search_type: str = "similarity") -> dict:
    retriever = get_retriever(k=k, search_type=search_type)
    docs = retriever.invoke(question)
    context = format_docs(docs)
    answer = (rag_prompt | get_llm() | StrOutputParser()).invoke(
        {"context": context, "question": question}
    )
    sources = []
    seen = set()
    for d in docs:
        src = d.metadata.get("source", "unknown")
        page = d.metadata.get("page", "-")
        key = (src, page)
        if key not in seen:
            seen.add(key)
            sources.append(
                {
                    "source": src,
                    "page": page,
                    "snippet": d.page_content.strip()[:300],
                }
            )
    return {"answer": answer, "sources": sources, "docs": docs}

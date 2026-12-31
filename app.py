import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from studybuddy.chains import make_flashcards, study_chain
from studybuddy.rag import ask_with_sources, summarise_map_reduce
from studybuddy.loaders import load_all
from studybuddy.chat import chat, create_history

st.set_page_config(page_title="StudyBuddy v0.1", page_icon="📚", layout="wide")

if "history" not in st.session_state:
    st.session_state.history = create_history()
if "sidebar_output" not in st.session_state:
    st.session_state.sidebar_output = None

with st.sidebar:
    st.header("Study Tools")
    topic = st.text_input("Topic", placeholder="e.g., Process vs Thread, DNS, ACID")
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)

    col1, col2 = st.columns(2)
    explain_clicked = col1.button("Explain", use_container_width=True)
    flashcards_clicked = col2.button("Flashcards", use_container_width=True)

    if st.button("Summarise my notes", use_container_width=True):
        with st.spinner("Loading data/ and summarising..."):
            docs = load_all("data")
            summary = summarise_map_reduce(docs)
            st.session_state.sidebar_output = ("summary", f"{len(docs)} doc(s) in data/", summary)

    note_question = st.text_input("Ask my notes", placeholder="Ask a question about your notes...")
    if st.button("Ask my notes", use_container_width=True) and note_question.strip():
        with st.spinner("Searching notes and generating grounded answer..."):
            result = ask_with_sources(note_question.strip())
            st.session_state.sidebar_output = ("rag", note_question.strip(), result)

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.history = create_history()
        st.session_state.sidebar_output = None
        st.rerun()

    if explain_clicked:
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            with st.spinner("Generating revision notes..."):
                notes = study_chain.invoke({"level": level, "topic": topic.strip()})
                st.session_state.sidebar_output = ("explain", topic.strip(), notes)

    if flashcards_clicked:
        if not topic.strip():
            st.warning("Enter a topic first.")
        else:
            with st.spinner("Generating 5 flashcards..."):
                card_set = make_flashcards(topic.strip(), count=5)
                st.session_state.sidebar_output = ("flashcards", topic.strip(), card_set)

    if st.session_state.sidebar_output:
        mode, out_topic, data = st.session_state.sidebar_output
        st.divider()
        if mode == "explain":
            st.subheader(f"Revision Notes: {out_topic}")
            st.markdown(data)
        elif mode == "summary":
            st.subheader(f"Notes Summary ({out_topic})")
            st.markdown(data)
        elif mode == "rag":
            st.subheader(f"Ask my notes: {out_topic}")
            st.markdown(data["answer"])
            with st.expander("Sources"):
                if not data["sources"]:
                    st.write("No sources retrieved.")
                for item in data["sources"]:
                    st.markdown(f"**{item['source']}** (page: {item['page']})")
                    st.caption(item["snippet"])
        elif mode == "flashcards":
            st.subheader(f"Flashcards: {out_topic}")
            for i, card in enumerate(data.cards, 1):
                with st.expander(f"Q{i}: {card.question}"):
                    st.write(card.answer)

st.title("StudyBuddy")
st.caption("v0.1 — Conversational memory, revision chains, and flashcards")

for msg in st.session_state.history[1:]:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

if prompt := st.chat_input("Ask me anything you are studying..."):
    st.chat_message("user").write(prompt)
    with st.spinner("Thinking..."):
        reply, updated_history = chat(
            st.session_state.history,
            prompt,
            keep_last_messages=10,
        )
        st.session_state.history = updated_history
    st.chat_message("assistant").write(reply)

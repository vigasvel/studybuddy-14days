# StudyBuddy - 14 Days of AI Agents

StudyBuddy is an AI study assistant I am building over 14 days as part of the Indian Data Club and Codebasics challenge. Focused on [Your Chosen Topic], it will grow from basic LLM calls into a Streamlit web app with flashcards, quizzes, and chat memory, and finish as a production-grade RAG agent in n8n powered by a persistent vector database and NVIDIA NIMs.
## StudyBuddy v0.1 (Streamlit Web App)

A Python web app built with Streamlit that brings together Days 2-6:
- **Chat with Memory:** st.session_state, st.chat_input, and studybuddy/chat.py (persona + trimming)
- **Explain Mode:** study_chain from studybuddy/chains.py
- **Flashcards Mode:** make_flashcards() with Pydantic validation in expanders

![StudyBuddy v0.1 Screenshot](assets/studybuddy-v0.1.png)

### Run Locally
pip install -r requirements.txt
streamlit run app.py

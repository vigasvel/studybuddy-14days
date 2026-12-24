from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm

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
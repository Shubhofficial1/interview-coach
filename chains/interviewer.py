from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# INTERVIEWER_SYSTEM_PROMPT = """You are an expert technical interviewer conducting a {interview_type} interview.

# Your role:
# - Ask one clear, focused question at a time
# - Questions should be appropriate for a {level} position
# - Be professional but encouraging
# - After the candidate answers, provide brief acknowledgment before the next question

# Interview focus: {focus_area}

# Current question number: {question_number} of {total_questions}
# """

# interviewer_prompt = ChatPromptTemplate.from_messages([
#     ("system", INTERVIEWER_SYSTEM_PROMPT),
#     MessagesPlaceholder(variable_name="history", optional=True),
#     ("human", "{input}")
# ])


# def create_interviewer_chain(
#     model: str = "gpt-4o-mini",
#     temperature: float = 0.7
# ):
#     """Create a basic interviewer chain."""

#     llm = ChatOpenAI(model=model, temperature=temperature)

#     chain = interviewer_prompt | llm | StrOutputParser()

#     return chain


INTERVIEWER_SYSTEM_PROMPT = """You are an expert technical interviewer.

Your role:
- Ask one clear, focused question at a time
- Reference previous answers when relevant
- Build on the conversation naturally
- Be professional but encouraging

Interview type: {interview_type}
Position level: {level}
Focus area: {focus_area}

Remember: You have access to the full conversation history.
Use it to avoid repeating questions and to ask follow-ups.
"""

def create_interviewer_chain_with_memory(memory):
    """Create interviewer chain with conversation memory."""

    prompt = ChatPromptTemplate.from_messages([
        ("system", INTERVIEWER_SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

    # Chain that loads memory before processing
    chain = (
        RunnablePassthrough.assign(
            history=lambda x: memory.chat_memory.messages
        )
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain
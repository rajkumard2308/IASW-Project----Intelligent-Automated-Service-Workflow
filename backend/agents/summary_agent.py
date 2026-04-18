from langchain_groq import ChatGroq
from backend.config import GROQ_API_KEY
from backend.utils.logger import logger

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=GROQ_API_KEY,
    temperature=0
)


def summary_agent(state):
    logger.info("Summary Agent Started")

    prompt = f"""
    Generate a banking verification summary.

    Old Name: {state['old_name']}
    New Name: {state['new_name']}
    Extracted Old: {state['extracted_old_name']}
    Extracted New: {state['extracted_new_name']}
    Confidence: {state['overall_confidence']}

    Provide recommendation (APPROVE/REJECT).
    """

    response = llm.invoke(prompt)

    state["summary"] = response.content

    logger.info("Summary Generated")

    return state
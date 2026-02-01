from langchain_groq import ChatGroq
from langchain.agents import initialize_agent, AgentType
import os

from app.tools import find_nearest_station

def create_agent():
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    tools = [find_nearest_station]

    # Use ZERO_SHOT_REACT_DESCRIPTION instead of OPENAI_FUNCTIONS
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,  # Changed this!
        verbose=True,
        handle_parsing_errors=True
    )

    return agent
# agent.py (or wherever this lives)

def run_agent(user_text: str) -> str:
    agent = create_agent()

    try:
        response = agent.run(user_text)
        return response
    except Exception:
        return "ESCALATE"

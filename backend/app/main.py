from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv # Import load_dotenv

# Load environment variables from .env file
load_dotenv() 

# You can optionally verify if it loaded (remove this line in production)
if not os.getenv("OPENAI_API_KEY"):
    print("Warning: OPENAI_API_KEY not found in environment variables!")

# ... rest of your code
from app.agent import create_agent

app = FastAPI()
agent_executor = create_agent()

class UserQuery(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ShrutAI running"}

@app.post("/chat")
def chat(query: UserQuery):
    response = agent_executor.invoke({
        "input": query.message
    })

    return {
        "reply": response["output"]
    }

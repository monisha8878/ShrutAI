from fastapi import FastAPI, Request
from .agent import run_agent

app = FastAPI()

@app.post("/vapi/webhook")
async def vapi_webhook(req: Request):
    payload = await req.json()

    # This is what the user said (after STT)
    user_text = payload["message"]["content"]

    response = run_agent(user_text)

    # Escalation path
    if response == "ESCALATE":
        return {
            "tool": "transfer_call",
            "name": "warm_transfer_to_human"
        }

    # Normal reply
    return {
        "message": {
            "role": "assistant",
            "content": response
        }
    }

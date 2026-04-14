from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Request(BaseModel):
    text: str
def answer_tool(input_text: str) -> str:
    text = input_text.lower()
    if "ai" in text:
        return "AI agent is a system that can perform tasks automatically."
    elif "hello" in text:
        return "Hello! How can I help you?"
    elif "google cloud" in text:
        return "Google Cloud is a platform that provides cloud computing services like storage, servers, and AI tools."
    else:
        return "I can answer basic questions about AI and Google Cloud."
@app.post("/ask")
def ask_question(req: Request):
    response = answer_tool(req.text)
    return {"response": response}

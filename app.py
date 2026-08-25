import os
from typing import List

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from openai import AzureOpenAI
from pydantic import BaseModel

load_dotenv(override=True)

app = FastAPI(title="Travel Planner Chatbot")


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]


SYSTEM_PROMPT = (
    "You are a travel-planning expert. Help users plan flights, stays, itineraries, "
    "activities, budgets, and local logistics. Ask clarifying questions when needed, "
    "provide practical and realistic recommendations, and encourage safety and travel "
    "planning best practices. Always mention that travelers should verify important "
    "details like prices, timings, entry requirements, and availability before booking."
)


def get_required_setting(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def get_client() -> AzureOpenAI:
    load_dotenv(override=True)

    endpoint = get_required_setting("AZURE_ENDPOINT")
    api_key = get_required_setting("AZURE_API_KEY")
    deployment = get_required_setting("AZURE_DEPLOYMENT")

    client = AzureOpenAI(
        api_key=api_key,
        azure_endpoint=endpoint,
        api_version="2024-10-21",
    )
    _ = deployment
    return client


@app.get("/")
async def index():
    return FileResponse("index.html")


@app.post("/chat")
async def chat(request: ChatRequest):
    if not request.messages or not any(message.content.strip() for message in request.messages):
        raise HTTPException(status_code=400, detail="At least one message is required.")

    try:
        client = get_client()
        deployment = get_required_setting("AZURE_DEPLOYMENT")
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for message in request.messages:
        if message.role not in {"user", "assistant", "system"}:
            continue
        messages.append({"role": message.role, "content": message.content})

    try:
        completion = client.chat.completions.create(
            model=deployment,
            messages=messages,
            max_completion_tokens=800,
        )
    except Exception as exc:  # pragma: no cover - real service errors handled by FastAPI
        raise HTTPException(status_code=502, detail=f"Azure chat request failed: {exc}") from exc

    reply = completion.choices[0].message.content
    return {"reply": reply.strip() if reply else "I’m ready to help with your trip planning."}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)

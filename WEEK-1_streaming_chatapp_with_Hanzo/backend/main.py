import os
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from openai import APIError, AsyncOpenAI, AuthenticationError, RateLimitError
from openai.types.chat import ChatCompletionMessageParam
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()


class ChatMessage(BaseModel):
    # Limit each turn before it reacnces Hanzo
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=10000)


class ChatRequest(BaseModel):
    # keep model choice and history inside project boundaries
    model: Literal["enso-auto", "zen6"] = "enso-auto"
    messages: list[ChatMessage] = Field(min_length=1, max_length=20)



app = FastAPI(
    title="Hanzo Streaming Chat Server"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "message": "Server is running on http://127.0.0.1:8000 "
    }



@app.get("/api/health")
async def health() -> dict[str, str]:
    return {
        "status": "ok"
    }




# creating our Hanzo client
def get_hanzo_client() -> AsyncOpenAI:
    # Read the secret only inside the Python service
    api_key = os.getenv("HANZO_API_KEY")
    if not api_key:
        raise HTTPException(500, "HANZO_API_KEY is not configured.")
    return AsyncOpenAI(
        api_key=api_key,
        base_url="https://api.hanzo.ai/v1",
        max_retries=0,
    )





# creating the chat endpoint
@app.post("/api/chat/stream")
async def chat(payload: ChatRequest) -> StreamingResponse:

    # Convert validated messages into the format expected by Hanzo
    messages: list[ChatCompletionMessageParam] = []

    for message in payload.messages:
        if message.role == "user":
            messages.append({
                "role": "user",
                "content": message.content,
            })
        else:
            messages.append({
                "role": "assistant",
                "content": message.content,
            })

    try:
        stream = await get_hanzo_client().chat.completions.create(
            model=payload.model,
            messages=messages,
            stream=True
        )

    except AuthenticationError as error:
        raise HTTPException(
            401, "Hanzo rejected the API key."
        ) from error

    except RateLimitError as error:
        raise HTTPException(
            429, "Hanzo rate limit reached."
        ) from error

    except APIError as error:
        raise HTTPException(
            502, "Hanzo request failed."
        ) from error



    async def text_chunks():
        try:
            async for chunk in stream:
                # Some chunks may contain metadata without choices
                if not chunk.choices:
                    continue

                delta = chunk.choices[0].delta
                content = delta.content

                if content and isinstance(content, str):
                    yield content

        finally:
            await stream.close()



    return StreamingResponse(
        text_chunks(),
        media_type="text/plain",
        headers={"Cache-Control": "no-cache"},
    )
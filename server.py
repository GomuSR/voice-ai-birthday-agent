import os
import json
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, Response

load_dotenv()

app = FastAPI()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


@app.get("/")
async def home():
    return FileResponse("index.html")


@app.post("/session")
async def create_session(request: Request):

    sdp = await request.body()

    session_config = {
        "type": "realtime",
        "model": "gpt-realtime-2.1-mini",
        "audio": {
            "output": {
                "voice": "marin"
            }
        }
    }

    async with httpx.AsyncClient() as client:

        response = await client.post(
            "https://api.openai.com/v1/realtime/calls",

            headers={
                "Authorization": f"Bearer {OPENAI_API_KEY}"
            },

            files={
                "sdp": (
                    None,
                    sdp,
                    "application/sdp"
                ),
                "session": (
                    None,
                    json.dumps(session_config),
                    "application/json"
                )
            }
        )

    return Response(
        content=response.content,
        status_code=response.status_code,
        media_type=response.headers.get(
            "content-type",
            "application/sdp"
        )
    )
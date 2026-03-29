"""AutoFlow AI FastAPI backend.

Run with: uvicorn main:app --reload
"""

import json
import os
from typing import Any, Dict

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles


from agents.orchestrator import OrchestratorAgent


def _default_log_path() -> str:
    """Return the path to logs/logs.json relative to this file."""
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "logs", "logs.json"))


class OnboardingRequest(BaseModel):
    """Expected JSON payload for the onboarding endpoint."""

    name: str
    email: str = ""
    role: str = ""


app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
orchestrator = OrchestratorAgent()
last_result: Dict[str, Any] = {}
LOG_FILE = _default_log_path()


@app.get("/")
def root():
    """Basic health check message."""
    return {"message": "AutoFlow AI Backend Running"}


@app.post("/start-onboarding")
def start_onboarding(payload: OnboardingRequest):
    """Run the onboarding orchestrator and store the last result."""
    global last_result
    data = payload.dict()
    result = orchestrator.run(data)
    last_result = result
    return result


@app.get("/status")
def status():
    """Return the most recent onboarding run result."""
    return last_result


@app.get("/logs")
def get_logs():
    """Read logs/logs.json and return its content as JSON list."""
    if not os.path.exists(LOG_FILE):
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (OSError, json.JSONDecodeError):
        return []


import os
import requests
import time

from fastapi import APIRouter, HTTPException, Query
from app.schemas.ollama_schema import OllamaRequest, OllamaResponse

router = APIRouter()
fake_ollama_response = {
    "model": "llama2",
    "response": "This is a sample response from the Ollama API.",
    "eval_count": 5,
    "eval_duration": 1234
}

@router.get("/generate", response_model=OllamaResponse)
async def read_items():
    """
    Retrieve all items from the database.
    """
    return fake_ollama_response

@router.post("/generate-completions", response_model=OllamaResponse)
async def generate_completions(request: OllamaRequest):
    """
    Generate text completions using the Ollama API.
    """

    OLLAMA_URL = os.getenv("OLLAMA_URL", "http://host.docker.internal:11434")
    print(f"Using Ollama URL: {OLLAMA_URL}")
    if not OLLAMA_URL:
        raise HTTPException(status_code=500, detail="Ollama URL is not configured.")

    payload = {
        "model": request.model,
        "prompt": request.prompt,
        "max_tokens": 512,
        "temperature": 0.7,
        "top_p": 0.9,
        "n": 1,
        "stream": False
    }

    start_time = time.time()
    try:
        response = requests.post(f"{OLLAMA_URL}/api/generate", json=payload)
        response.raise_for_status()
    except requests.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error communicating with Ollama API: {e}")
    response_data = response.json()
    response = OllamaResponse(
        model=response_data.get("model", ""),
        response=response_data.get("response", ""),
        eval_count=response_data.get("eval_count", None),
        eval_duration=response_data.get("eval_duration", None)
    )
    end_time = time.time()
    duration = int((end_time - start_time) * 1000)
    print(f"Request duration: {duration} ms")
    return response
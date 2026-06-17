from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.config import settings
from app.models import HealthResponse, TriageRequest, TriageResponse
from app.ollama_client import OllamaClient, OllamaClientError
from app.triage import SYSTEM_PROMPT, build_user_prompt, parse_json_object, validate_response

router = APIRouter()
client = OllamaClient()


@router.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    is_reachable = await client.ping()
    return HealthResponse(
        status="ok" if is_reachable else "degraded",
        ollama_base_url=settings.ollama_base_url,
        ollama_model=settings.ollama_model,
    )


@router.post("/triage", response_model=TriageResponse)
async def triage(request: TriageRequest) -> TriageResponse:
    prompt = build_user_prompt(request.text, request.context)

    try:
        raw = await client.generate(SYSTEM_PROMPT, prompt)
        payload = parse_json_object(raw)
        return validate_response(payload)
    except OllamaClientError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except (ValueError, KeyError, TypeError) as exc:
        raise HTTPException(status_code=502, detail=f"Invalid model output: {exc}") from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

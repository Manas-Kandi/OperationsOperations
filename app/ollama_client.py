from __future__ import annotations

import httpx

from app.config import settings


class OllamaClientError(RuntimeError):
    pass


class OllamaClient:
    def __init__(self) -> None:
        self.base_url = settings.ollama_base_url.rstrip("/")
        self.model = settings.ollama_model
        self.temperature = settings.ollama_temperature
        self.timeout_seconds = settings.ollama_timeout_seconds

    async def generate(self, system: str, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "system": system,
            "stream": False,
            "options": {"temperature": self.temperature},
        }

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            try:
                response = await client.post(url, json=payload)
                response.raise_for_status()
            except httpx.HTTPError as exc:
                raise OllamaClientError(f"Failed to call Ollama at {url}: {exc}") from exc

        data = response.json()
        if "response" not in data:
            raise OllamaClientError(f"Unexpected Ollama response shape: {data}")
        return data["response"]

    async def ping(self) -> bool:
        url = f"{self.base_url}/api/version"
        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            try:
                response = await client.get(url)
                response.raise_for_status()
                return True
            except httpx.HTTPError:
                return False

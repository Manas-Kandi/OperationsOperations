from pydantic import BaseModel, Field


class TriageRequest(BaseModel):
    text: str = Field(min_length=1, max_length=20000)
    context: str | None = Field(default=None, max_length=2000)


class TriageResponse(BaseModel):
    category: str
    priority: str
    routing: str
    confidence: float = Field(ge=0.0, le=1.0)
    summary: str
    reasoning: str
    next_action: str


class HealthResponse(BaseModel):
    status: str
    ollama_base_url: str
    ollama_model: str


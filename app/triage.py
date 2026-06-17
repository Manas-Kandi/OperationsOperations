from __future__ import annotations

import json
from typing import Any

from app.models import TriageResponse

SYSTEM_PROMPT = """You are a local triage engine.
Your job is to classify the input into a useful operational bucket.
Return only valid JSON matching the schema.

Rules:
- Be concise.
- Prefer stable, actionable categories.
- If uncertain, lower confidence and choose the closest practical bucket.
- Do not add markdown.
- Do not include keys outside the schema.

Schema:
{
  "category": "string",
  "priority": "low|medium|high|critical",
  "routing": "string",
  "confidence": 0.0,
  "summary": "string",
  "reasoning": "string",
  "next_action": "string"
}
"""

CATEGORY_GUIDE = """
Suggested categories:
- authentication
- billing
- bug
- feature_request
- incident
- data_issue
- account_access
- integration
- legal_compliance
- spam
- other
"""


def build_user_prompt(text: str, context: str | None = None) -> str:
    parts = ["Triage this item:", "", text.strip()]
    if context:
        parts.extend(["", f"Context: {context.strip()}"])
    parts.append("")
    parts.append(CATEGORY_GUIDE.strip())
    return "\n".join(parts)


def parse_json_object(raw: str) -> dict[str, Any]:
    raw = raw.strip()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        start = raw.find("{")
        end = raw.rfind("}")
        if start == -1 or end == -1 or end <= start:
            raise
        return json.loads(raw[start : end + 1])


def validate_response(payload: dict[str, Any]) -> TriageResponse:
    return TriageResponse.model_validate(payload)

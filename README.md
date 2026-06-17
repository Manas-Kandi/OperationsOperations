# Ollama Triage POC

This is a local proof of concept for using an Ollama-hosted Qwen 7B model as a triage engine.

## What it does

- Accepts free-form text, such as support tickets, bug reports, emails, or notes
- Sends the text to a local Ollama model
- Returns a structured triage result:
  - category
  - priority
  - routing suggestion
  - short rationale
  - confidence
  - recommended next action

## Why this POC is useful

A 7B model is strong when the task is:

- repetitive
- constrained
- label-driven
- supported by examples or rules
- okay with human review on ambiguous cases

This makes it a good first-pass triage layer for:

- support inboxes
- bug intake
- incident logs
- sales lead routing
- internal request queues

## Requirements

- Python 3.11+
- Ollama installed and running locally
- A Qwen 7B model pulled into Ollama

Example model names you may use:

- `qwen2.5:7b-instruct`
- `qwen2:7b-instruct`

Set `OLLAMA_MODEL` to the exact model tag you have locally.

## Setup

1. Create a virtual environment.
2. Install dependencies.
3. Start Ollama.
4. Run the app.

### Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Run

```bash
uvicorn app.main:app --reload
```

Open:

- http://127.0.0.1:8000

## Environment variables

- `OLLAMA_BASE_URL` defaults to `http://localhost:11434`
- `OLLAMA_MODEL` defaults to `qwen2.5:7b-instruct`
- `OLLAMA_TEMPERATURE` defaults to `0.1`
- `OLLAMA_TIMEOUT_SECONDS` defaults to `60`

## API

### `POST /api/triage`

Request:

```json
{
  "text": "Customer says login fails after password reset",
  "context": "Support ticket from the web app"
}
```

Response:

```json
{
  "category": "authentication",
  "priority": "high",
  "routing": "support.auth",
  "confidence": 0.86,
  "summary": "User reports login failures after resetting password.",
  "reasoning": "This looks like an authentication flow issue with likely customer impact.",
  "next_action": "Ask for timestamps and affected account details, then inspect auth logs."
}
```

## Notes

- The app uses a strict JSON output contract and retries malformed responses.
- The UI is intentionally simple so you can adapt it to your own queue or workflow.
- The default taxonomy is a starting point; edit it in `app/triage.py` to match your domain.


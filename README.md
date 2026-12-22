# TicketDesk

Small ticket tracker: a Flask JSON API and a Streamlit UI. Team standards are in RULES.yaml.

## Structure
- `backend/app.py`: Flask app factory `create_app()`. Defines HTTP routes, `require_api_key`
  (decorator that checks the `X-API-Key` header against the `API_KEY` env var) and
  `error_response(code, message, status)` (the only way to return an error).
- `backend/repository.py`: `TicketRepository`, the only code that talks to SQLite.
- `frontend/app.py`: Streamlit UI. Calls the API over HTTP with `requests`.
- `tests/test_api.py`: pytest tests using Flask's test client.

## Conventions
- API routes live under `/api/v1/`.
- Logging uses the `ticketdesk` logger from the `logging` module.
- Configuration and secrets come from environment variables.
- The frontend never imports backend code.
- Error responses look like `{"error": {"code": ..., "message": ...}}`.

## Run
    pip install -r requirements.txt
    set API_KEY=choose-any-value
    python -m backend.app
    streamlit run frontend/app.py
    pytest
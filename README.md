# TicketDesk

    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    export API_KEY=choose-any-value                     # PowerShell: $env:API_KEY="..."
    python -m backend.app
    streamlit run frontend/app.py                       # second terminal, same API_KEY
    pytest

Team standards live in RULES.yaml.

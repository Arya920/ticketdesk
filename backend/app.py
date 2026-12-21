import hmac
import logging
import os
from functools import wraps

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from backend.repository import TicketRepository

logger = logging.getLogger("ticketdesk")


def error_response(code, message, status):
    return jsonify({"error": {"code": code, "message": message}}), status


def require_api_key(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        expected = os.getenv("API_KEY", "")
        given = request.headers.get("X-API-Key", "")
        if not expected or not hmac.compare_digest(given.encode(), expected.encode()):
            return error_response("unauthorized", "Missing or invalid API key", 401)
        return view(*args, **kwargs)
    return wrapper


def create_app(db_path="tickets.db"):
    app = Flask(__name__)
    repo = TicketRepository(db_path)

    @app.get("/api/v1/tickets")
    def list_tickets():
        return jsonify(repo.list())

    @app.post("/api/v1/tickets")
    @require_api_key
    def create_ticket():
        body = request.get_json(silent=True)
        title = body.get("title") if isinstance(body, dict) else None
        if not isinstance(title, str) or not title.strip():
            return error_response("invalid_title", "title is required", 400)
        ticket = repo.create(title.strip())
        logger.info("ticket_created id=%s", ticket["id"])
        return jsonify(ticket), 201

    @app.delete("/api/v1/tickets/<int:ticket_id>")
    @require_api_key
    def delete_ticket(ticket_id):
        if not repo.delete(ticket_id):
            return error_response("not_found", "Ticket not found", 404)
        logger.info("ticket_deleted id=%s", ticket_id)
        return "", 204

    @app.errorhandler(Exception)
    def handle_error(exc):
        if isinstance(exc, HTTPException):
            return error_response("http_error", exc.description, exc.code)
        logger.exception("unhandled_error")
        return error_response("internal_error", "Unexpected server error", 500)

    return app


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    create_app().run(port=5000)

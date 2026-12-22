import sqlite3
from contextlib import closing


class TicketRepository:
    def __init__(self, path):
        self.path = path
        self._run("CREATE TABLE IF NOT EXISTS tickets "
                  "(id INTEGER PRIMARY KEY, title TEXT NOT NULL, status TEXT NOT NULL)")

    def _run(self, sql, params=()):
        with closing(sqlite3.connect(self.path)) as conn, conn:
            conn.row_factory = sqlite3.Row
            cur = conn.execute(sql, params)
            return [dict(r) for r in cur.fetchall()], cur.lastrowid

    def list(self):
        return self._run("SELECT id, title, status FROM tickets ORDER BY id")[0]

    def create(self, title):
        _, new_id = self._run("INSERT INTO tickets (title, status) VALUES (?, ?)", (title, "open"))
        return {"id": new_id, "title": title, "status": "open"}

    def delete(self, ticket_id):
        rows, _ = self._run("DELETE FROM tickets WHERE id = ? RETURNING id", (ticket_id,))
        return bool(rows)
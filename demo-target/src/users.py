"""Código de juguete que el agente revisará. Los PRs de prueba le meterán bugs."""
import sqlite3


def get_user(conn: sqlite3.Connection, user_id: int):
    cur = conn.execute("SELECT id, name FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()

"""
Configuración persistente para Promptercillos.
Guarda en SQLite las configuraciones de API y ajustes de la app.
"""

import sqlite3
import os
import json

DB_DIR = os.path.join(os.path.expanduser("~"), ".promptercillos")
DB_PATH = os.path.join(DB_DIR, "promptercillos.db")


def get_db() -> sqlite3.Connection:
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    _init_schema(conn)
    return conn


def _init_schema(conn: sqlite3.Connection):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS config (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS api_configs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            endpoint TEXT NOT NULL,
            api_key TEXT NOT NULL,
            model TEXT NOT NULL,
            is_default INTEGER DEFAULT 0
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS prompts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plantilla TEXT NOT NULL,
            titulo TEXT,
            prompt_completo TEXT NOT NULL,
            respuestas TEXT,
            fecha TEXT NOT NULL DEFAULT (datetime('now','localtime'))
        )
    """)
    conn.commit()


# ── Config simple ───────────────────────────────────────────
def get_config(key: str, default=None) -> str | None:
    conn = get_db()
    row = conn.execute("SELECT value FROM config WHERE key = ?", (key,)).fetchone()
    conn.close()
    return row["value"] if row else default


def set_config(key: str, value: str):
    conn = get_db()
    conn.execute(
        "INSERT OR REPLACE INTO config (key, value) VALUES (?, ?)", (key, value)
    )
    conn.commit()
    conn.close()


def get_theme() -> str:
    return get_config("theme", "dark")


def set_theme(theme: str):
    set_config("theme", theme)

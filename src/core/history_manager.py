"""
Gestor de historial — CRUD de prompts guardados en SQLite.
"""

import json
from src.core.config import get_db, DB_DIR
import os


MAX_HISTORY = 500


def save_prompt(plantilla: str, prompt_completo: str, respuestas: dict = None, titulo: str = None):
    """Guarda un prompt en el historial. Si supera el límite, elimina los más antiguos."""
    conn = get_db()
    respuestas_json = json.dumps(respuestas, ensure_ascii=False) if respuestas else None

    conn.execute(
        """INSERT INTO prompts (plantilla, titulo, prompt_completo, respuestas)
           VALUES (?, ?, ?, ?)""",
        (plantilla, titulo, prompt_completo, respuestas_json),
    )
    conn.commit()

    # Limpiar exceso
    count = conn.execute("SELECT COUNT(*) FROM prompts").fetchone()[0]
    if count > MAX_HISTORY:
        excess = count - MAX_HISTORY
        conn.execute(
            "DELETE FROM prompts WHERE id IN (SELECT id FROM prompts ORDER BY fecha ASC LIMIT ?)",
            (excess,),
        )
        conn.commit()

    conn.close()


def get_prompts(
    plantilla: str = None, query: str = None, limit: int = 100, offset: int = 0
) -> list[dict]:
    """Obtiene prompts del historial, con filtros opcionales."""
    conn = get_db()
    sql = "SELECT * FROM prompts WHERE 1=1"
    params = []

    if plantilla:
        sql += " AND plantilla = ?"
        params.append(plantilla)
    if query:
        sql += " AND (prompt_completo LIKE ? OR titulo LIKE ?)"
        params.extend([f"%{query}%", f"%{query}%"])

    sql += " ORDER BY fecha DESC LIMIT ? OFFSET ?"
    params.extend([limit, offset])

    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_prompt_by_id(prompt_id: int) -> dict | None:
    """Obtiene un prompt por su ID."""
    conn = get_db()
    row = conn.execute("SELECT * FROM prompts WHERE id = ?", (prompt_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def delete_prompt(prompt_id: int):
    """Elimina un prompt del historial."""
    conn = get_db()
    conn.execute("DELETE FROM prompts WHERE id = ?", (prompt_id,))
    conn.commit()
    conn.close()


def export_history(filepath: str) -> int:
    """Exporta todo el historial a un archivo JSON. Devuelve número de entradas."""
    conn = get_db()
    rows = conn.execute("SELECT * FROM prompts ORDER BY fecha DESC").fetchall()
    conn.close()

    data = [dict(r) for r in rows]
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return len(data)

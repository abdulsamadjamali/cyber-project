from __future__ import annotations

import json
import sqlite3
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "threat_intel.db"


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                query TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                reason TEXT NOT NULL,
                indicators TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )


def save_scan(query: str, result: dict[str, Any]) -> dict[str, Any]:
    created_at = datetime.now(UTC).isoformat()

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO scans (query, risk_level, risk_score, reason, indicators, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                query,
                result["risk_level"],
                result["risk_score"],
                result["reason"],
                json.dumps(result.get("indicators", [])),
                created_at,
            ),
        )

    return {
        "id": cursor.lastrowid,
        "query": query,
        "risk_level": result["risk_level"],
        "risk_score": result["risk_score"],
        "reason": result["reason"],
        "indicators": result.get("indicators", []),
        "created_at": created_at,
    }


def list_recent_scans(limit: int = 10) -> list[dict[str, Any]]:
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, query, risk_level, risk_score, reason, indicators, created_at
            FROM scans
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [
        {
            "id": row["id"],
            "query": row["query"],
            "risk_level": row["risk_level"],
            "risk_score": row["risk_score"],
            "reason": row["reason"],
            "indicators": json.loads(row["indicators"]),
            "created_at": row["created_at"],
        }
        for row in rows
    ]

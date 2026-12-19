from pathlib import Path
import sqlite3

from app.core.config import settings


def _db_path():

    prefix = "sqlite:///"

    if not settings.database_url.startswith(prefix):
        raise ValueError("This starter currently supports SQLite only.")

    return settings.database_url[len(prefix):]


def get_connection():

    path = _db_path()

    if path != ":memory:":
        Path(path).parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(path)

    connection.row_factory = sqlite3.Row

    return connection


def init_db():

    with get_connection() as conn:

        # Existing general incidents table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                severity TEXT NOT NULL,
                agent TEXT NOT NULL,
                status TEXT NOT NULL,
                source TEXT NOT NULL,
                summary TEXT NOT NULL,
                recommended_actions TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        # New mobile crash incidents table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS mobile_crashes (
                incident_id TEXT PRIMARY KEY,
                platform TEXT NOT NULL,
                app_version TEXT NOT NULL,
                os_version TEXT NOT NULL,
                device_model TEXT,
                stack_trace TEXT NOT NULL,
                logs TEXT,
                severity TEXT NOT NULL,
                summary TEXT NOT NULL,
                probable_root_cause TEXT NOT NULL,
                confidence TEXT NOT NULL,
                recommended_actions TEXT NOT NULL,
                historical_matches TEXT NOT NULL,
                historical_fix TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        conn.commit()
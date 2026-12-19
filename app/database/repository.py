import json

from app.database.connection import get_connection


# --------------------------------
# Existing general incident methods
# --------------------------------

def create_incident(item):

    with get_connection() as conn:

        conn.execute(
            """INSERT INTO incidents VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                item["id"],
                item["title"],
                item["description"],
                item["category"],
                item["severity"],
                item["agent"],
                item["status"],
                item["source"],
                item["summary"],
                json.dumps(item["recommended_actions"]),
                item["created_at"]
            )
        )

    return item


def _decode(row):

    if row is None:
        return None

    item = dict(row)

    item["recommended_actions"] = json.loads(
        item["recommended_actions"]
    )

    return item


def list_incidents():

    with get_connection() as conn:

        rows = conn.execute(
            "SELECT * FROM incidents ORDER BY created_at DESC"
        ).fetchall()

    return [_decode(row) for row in rows]


def get_incident(incident_id):

    with get_connection() as conn:

        row = conn.execute(
            "SELECT * FROM incidents WHERE id = ?",
            (incident_id,)
        ).fetchone()

    return _decode(row)


# --------------------------------
# New mobile crash methods
# --------------------------------

def create_mobile_crash(item):

    with get_connection() as conn:

        conn.execute(
            """
            INSERT INTO mobile_crashes (
                incident_id,
                platform,
                app_version,
                os_version,
                device_model,
                stack_trace,
                logs,
                severity,
                summary,
                probable_root_cause,
                confidence,
                recommended_actions,
                historical_matches,
                historical_fix,
                status,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                item["incident_id"],
                item["platform"],
                item["app_version"],
                item["os_version"],
                item.get("device_model"),
                item["stack_trace"],
                item.get("logs"),
                item["severity"],
                item["summary"],
                item["probable_root_cause"],
                item["confidence"],
                json.dumps(item["recommended_actions"]),
                json.dumps(item["historical_matches"]),
                json.dumps(item["historical_fix"]),
                item["status"],
                item["created_at"]
            )
        )

    return item


def _decode_mobile_crash(row):

    if row is None:
        return None

    item = dict(row)

    item["recommended_actions"] = json.loads(
        item["recommended_actions"]
    )

    item["historical_matches"] = json.loads(
        item["historical_matches"]
    )

    item["historical_fix"] = json.loads(
        item["historical_fix"]
    )

    return item


def get_mobile_crash(incident_id):

    with get_connection() as conn:

        row = conn.execute(
            """
            SELECT * FROM mobile_crashes
            WHERE incident_id = ?
            """,
            (incident_id,)
        ).fetchone()

    return _decode_mobile_crash(row)


def list_mobile_crashes():

    with get_connection() as conn:

        rows = conn.execute(
            """
            SELECT * FROM mobile_crashes
            ORDER BY created_at DESC
            """
        ).fetchall()

    return [
        _decode_mobile_crash(row)
        for row in rows
    ]

import sqlite3
import json
from src.database import DB_PATH


def initialize_memory():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (
                event_id INTEGER PRIMARY KEY,
                object_type TEXT,
                color TEXT,
                model TEXT,
                location TEXT,
                activity TEXT,
                first_seen TEXT,
                last_seen TEXT,
                frame_ids TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                alert_id INTEGER PRIMARY KEY,
                timestamp TEXT,
                location TEXT,
                alert_type TEXT,
                severity TEXT,
                message TEXT,
                frame_ids TEXT,
                recommendation TEXT
            )
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_event_object
            ON events(object_type)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_alert_time
            ON alerts(timestamp)
        """)


def save_event(event):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT OR REPLACE INTO events
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            event["event_id"],
            event["object_type"],
            event["color"],
            event["model"],
            event["location"],
            event["activity"],
            event["first_seen"],
            event["last_seen"],
            json.dumps(event["frame_ids"])
        ))


def save_alert(alert):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT OR REPLACE INTO alerts
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            alert["alert_id"],
            alert["timestamp"],
            alert["location"],
            alert["alert_type"],
            alert["severity"],
            alert["message"],
            json.dumps(alert["frame_ids"]),
            alert["recommendation"]
        ))


def get_events():

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM events
            ORDER BY first_seen
        """).fetchall()

        events = [dict(row) for row in rows]

        for event in events:
            event["frame_ids"] = json.loads(
                event["frame_ids"]
            )

        return events


def get_alerts():

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM alerts
            ORDER BY timestamp
        """).fetchall()

        alerts = [dict(row) for row in rows]

        for alert in alerts:
            alert["frame_ids"] = json.loads(
                alert["frame_ids"]
            )

        return alerts

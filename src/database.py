
import sqlite3
from pathlib import Path


DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "droneguard.db"
)


# 1. Initialize database
def initialize_database():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS frames (
                frame_id INTEGER PRIMARY KEY,
                timestamp TEXT NOT NULL,
                location TEXT NOT NULL,
                altitude_m REAL,
                description TEXT,
                object_type TEXT,
                color TEXT,
                model TEXT,
                activity TEXT
            )
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_timestamp
            ON frames(timestamp)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_object
            ON frames(object_type)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_location
            ON frames(location)
        """)


# 2. Save analyzed frame
def save_frame(frame):

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            INSERT OR IGNORE INTO frames
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            frame["frame_id"],
            frame["timestamp"],
            frame["location"],
            frame["altitude_m"],
            frame["description"],
            frame["object_type"],
            frame["color"],
            frame["model"],
            frame["activity"]
        ))


# 3. Retrieve all frames
def get_all_frames():

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM frames
            ORDER BY timestamp
        """).fetchall()

        return [dict(row) for row in rows]


# 4. Search frames using filters
def search_frames(
    object_type=None,
    location=None,
    start_time=None,
    end_time=None,
    activity=None
):

    query = "SELECT * FROM frames WHERE 1=1"
    params = []

    if object_type:
        query += " AND object_type = ?"
        params.append(object_type.lower())

    if location:
        query += " AND location = ? COLLATE NOCASE"
        params.append(location)

    if start_time:
        query += " AND timestamp >= ?"
        params.append(start_time)

    if end_time:
        query += " AND timestamp <= ?"
        params.append(end_time)

    if activity:
        query += " AND activity = ?"
        params.append(activity.lower())

    query += " ORDER BY timestamp"

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute(
            query, params
        ).fetchall()

        return [dict(row) for row in rows]

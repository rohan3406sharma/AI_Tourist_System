# database/db.py — Database initialisation and CRUD helpers

import sqlite3
import json
import os
import sys

# Allow imports from project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config
from database.models import CREATE_PLACES_TABLE, CREATE_QUERIES_TABLE


def get_connection():
    """Return a SQLite connection with row_factory for dict-like access."""
    conn = sqlite3.connect(config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create tables and seed data from tourist_places.json if empty."""
    os.makedirs(os.path.dirname(config.DATABASE_PATH), exist_ok=True)
    conn = get_connection()
    cur  = conn.cursor()

    # Create tables
    cur.execute(CREATE_PLACES_TABLE)
    cur.execute(CREATE_QUERIES_TABLE)
    conn.commit()

    # Seed only if table is empty
    cur.execute("SELECT COUNT(*) FROM tourist_places")
    if cur.fetchone()[0] == 0:
        _seed_places(cur, conn)

    conn.close()
    print("[DB] Database initialised successfully.")


def _seed_places(cur, conn):
    """Load tourist_places.json into the database."""
    with open(config.TOURIST_DATA_PATH, "r") as f:
        places = json.load(f)

    for p in places:
        cur.execute(
            """INSERT INTO tourist_places
               (name, city, category, rating, cost, latitude, longitude, description)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (p["name"], p["city"], p["category"], p["rating"],
             p["cost"], p["latitude"], p["longitude"], p.get("description", ""))
        )
    conn.commit()
    print(f"[DB] Seeded {len(places)} tourist places.")


def get_all_places(city: str) -> list[dict]:
    """Fetch all places for a given city."""
    conn = get_connection()
    cur  = conn.cursor()
    cur.execute("SELECT * FROM tourist_places WHERE LOWER(city) = LOWER(?)", (city,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def log_query(city: str, interests: list, budget: str, days: int):
    """Persist a user query for analytics."""
    conn = get_connection()
    conn.execute(
        "INSERT INTO user_queries (city, interests, budget, days) VALUES (?, ?, ?, ?)",
        (city, ",".join(interests), budget, days)
    )
    conn.commit()
    conn.close()

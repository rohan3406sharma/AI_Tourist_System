# database/models.py — SQL schema definitions

CREATE_PLACES_TABLE = """
CREATE TABLE IF NOT EXISTS tourist_places (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT    NOT NULL,
    city        TEXT    NOT NULL,
    category    TEXT    NOT NULL,
    rating      REAL    NOT NULL,
    cost        REAL    NOT NULL,
    latitude    REAL    NOT NULL,
    longitude   REAL    NOT NULL,
    description TEXT
);
"""

CREATE_QUERIES_TABLE = """
CREATE TABLE IF NOT EXISTS user_queries (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    city        TEXT    NOT NULL,
    interests   TEXT    NOT NULL,
    budget      TEXT    NOT NULL,
    days        INTEGER NOT NULL,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);
"""

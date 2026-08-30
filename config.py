# config.py — Central configuration for AI Tourist System

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database
DATABASE_PATH = os.path.join(BASE_DIR, "database", "tourist.db")

# Data files
TOURIST_DATA_PATH = os.path.join(BASE_DIR, "data", "tourist_places.json")
CITY_GRAPH_PATH   = os.path.join(BASE_DIR, "data", "city_graph.json")

# Scoring weights (heuristic model)
WEIGHT_INTEREST  = 5.0   # Match to user interest category
WEIGHT_RATING    = 2.0   # Place rating (out of 5)
WEIGHT_DISTANCE  = -0.5  # Penalty per km from city centre

# Budget thresholds (entry cost in INR)
BUDGET_LIMITS = {
    "low":    100,
    "medium": 500,
    "high":   float("inf"),
}

# Maximum attractions shown per day
PLACES_PER_DAY = 3

# Flask
SECRET_KEY = "ai-tourist-secret-2024"
DEBUG      = True

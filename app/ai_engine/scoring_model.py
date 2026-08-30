# app/ai_engine/scoring_model.py
# ─────────────────────────────────────────────────────────────
# HEURISTIC SCORING MODEL
# Ranks tourist places using a weighted multi-factor formula:
#
#   Score(place) = W_interest × interest_match
#                + W_rating   × rating
#                + W_distance × distance_from_centre
#
# This is a classical AI heuristic evaluation function.
# ─────────────────────────────────────────────────────────────

import math
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
import config

# Approximate city-centre coordinates
CITY_CENTRES = {
    "pune": (18.5204, 73.8567),
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
}


def _haversine_km(lat1, lon1, lat2, lon2) -> float:
    """Great-circle distance in kilometres using the Haversine formula."""
    R = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi   = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.asin(math.sqrt(a))


def score_place(place: dict, interests: list[str], city: str) -> float:
    """
    Compute heuristic score for a single tourist place.

    Components:
      interest_match — binary: 1 if place category in user interests, else 0
      rating_weight  — normalised rating contribution
      distance_factor— penalty for distance from city centre (km)
    """
    # Interest match (binary heuristic)
    interest_match = 1.0 if place["category"].lower() in [i.lower() for i in interests] else 0.5

    # Rating contribution (scaled 0–5)
    rating_score = place["rating"]

    # Distance penalty
    centre = CITY_CENTRES.get(city.lower(), (18.5204, 73.8567))
    dist_km = _haversine_km(place["latitude"], place["longitude"], centre[0], centre[1])

    # Heuristic formula
    score = (config.WEIGHT_INTEREST * interest_match
             + config.WEIGHT_RATING  * rating_score
             + config.WEIGHT_DISTANCE * dist_km)

    return round(score, 4)


def rank_places(places: list[dict], interests: list[str], city: str) -> list[dict]:
    """Add heuristic score to each place and return sorted list (desc)."""
    for place in places:
        place["score"] = score_place(place, interests, city)

    return sorted(places, key=lambda p: p["score"], reverse=True)

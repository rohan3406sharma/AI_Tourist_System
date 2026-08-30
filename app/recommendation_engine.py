# app/recommendation_engine.py
# ─────────────────────────────────────────────────────────────
# RECOMMENDATION ENGINE
# Orchestrates the full AI pipeline:
#   1. Fetch candidate places from DB
#   2. Apply rule-based filtering (rule_engine)
#   3. Rank with heuristic scoring (scoring_model)
#   4. Optimise route (route_planner)
#   5. Generate day-by-day itinerary
# ─────────────────────────────────────────────────────────────

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.db import get_all_places, log_query
from app.ai_engine.rule_engine   import apply_rules, explain_rules
from app.ai_engine.scoring_model import rank_places
from app.ai_engine.route_planner  import optimise_route
from app.preference_analyzer      import analyze
import config


def generate_recommendations(preferences: dict) -> dict:
    """
    Full AI pipeline entry point.

    Parameters
    ----------
    preferences : dict — output of input_parser.parse_input()

    Returns
    -------
    dict with keys:
      recommendations, itinerary, rule_explanations, constraints
    """
    city      = preferences["city"]
    interests = preferences["interests"]
    budget    = preferences["budget"]
    days      = preferences["days"]

    # ── Step 1: Fetch knowledge base ─────────────────────────
    all_places = get_all_places(city)
    if not all_places:
        return {
            "recommendations": [],
            "itinerary": [],
            "rule_explanations": [],
            "constraints": {},
            "error": f"No tourist data found for city: {city}"
        }

    # ── Step 2: Rule-based filtering ─────────────────────────
    rule_explanations = explain_rules(interests, budget)
    filtered_places   = apply_rules(all_places, interests, budget)

    # ── Step 3: Heuristic scoring & ranking ──────────────────
    ranked_places = rank_places(filtered_places, interests, city)

    # ── Step 4: Trim to budget of max_places ─────────────────
    constraints = analyze(preferences)
    top_places  = ranked_places[: constraints["max_places"]]

    # ── Step 5: Route optimisation (graph search) ─────────────
    optimised = optimise_route(top_places)

    # ── Step 6: Build day-by-day itinerary ───────────────────
    itinerary = _build_itinerary(optimised, days, constraints["places_per_day"])

    # ── Persist query ─────────────────────────────────────────
    log_query(city, interests, budget, days)

    return {
        "recommendations": optimised,
        "itinerary":        itinerary,
        "rule_explanations": rule_explanations,
        "constraints":       constraints,
    }


def _build_itinerary(places: list[dict], days: int, per_day: int) -> list[dict]:
    """Split the ordered place list into days."""
    itinerary = []
    for day_num in range(1, days + 1):
        start = (day_num - 1) * per_day
        end   = start + per_day
        day_places = places[start:end]
        if day_places:
            itinerary.append({
                "day":    day_num,
                "places": day_places,
            })
    return itinerary

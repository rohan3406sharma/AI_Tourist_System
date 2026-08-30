# app/preference_analyzer.py
# ─────────────────────────────────────────────────────────────
# PREFERENCE ANALYZER
# Translates parsed user preferences into concrete constraints
# consumed by the rule engine and scoring model.
# ─────────────────────────────────────────────────────────────

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config


def analyze(preferences: dict) -> dict:
    """
    Derive AI constraints from structured user preferences.

    Returns a constraint dict with:
      - budget_limit    : max entry cost in INR
      - allowed_cats    : categories to consider
      - max_places      : total places to recommend
      - places_per_day  : daily visit capacity
    """
    budget_limit = config.BUDGET_LIMITS.get(preferences["budget"], float("inf"))
    days         = preferences["days"]
    places_per_day = config.PLACES_PER_DAY
    max_places   = days * places_per_day

    # Extended category set (e.g. adventure includes nature)
    from app.ai_engine.rule_engine import INTEREST_CATEGORY_MAP
    allowed_cats = set()
    for interest in preferences["interests"]:
        allowed_cats.update(INTEREST_CATEGORY_MAP.get(interest, [interest]))

    return {
        "budget_limit":    budget_limit,
        "allowed_cats":    allowed_cats,
        "max_places":      max_places,
        "places_per_day":  places_per_day,
        "days":            days,
    }






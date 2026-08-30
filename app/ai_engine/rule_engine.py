# app/ai_engine/rule_engine.py
# ─────────────────────────────────────────────────────────────
# RULE-BASED EXPERT SYSTEM
# Implements classical IF-THEN production rules to filter tourist
# places based on user preferences — a core AI concept.
# ─────────────────────────────────────────────────────────────

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))
import config

# ── Knowledge base: interest → allowed categories ──────────────
INTEREST_CATEGORY_MAP = {
    "history":   ["history"],
    "nature":    ["nature"],
    "adventure": ["adventure", "nature"],   # Adventure lovers also enjoy nature
    "culture":   ["culture", "history"],    # Culture covers heritage too
}

# ── Rules ───────────────────────────────────────────────────────
def apply_rules(places: list[dict], interests: list[str], budget: str) -> list[dict]:
    """
    Apply rule-based filtering.

    Rule 1 – Interest Rule:
        IF interest == X THEN keep only categories mapped to X
    Rule 2 – Budget Rule:
        IF budget == 'low'    THEN remove places with cost > LOW_LIMIT
        IF budget == 'medium' THEN remove places with cost > MED_LIMIT
        IF budget == 'high'   THEN keep all places
    Rule 3 – Rating Floor Rule:
        IF rating < 3.5 THEN discard place (minimum quality gate)
    """
    budget_limit = config.BUDGET_LIMITS.get(budget.lower(), float("inf"))

    # Collect all allowed categories across all user interests
    allowed_categories = set()
    for interest in interests:
        cats = INTEREST_CATEGORY_MAP.get(interest.lower(), [interest.lower()])
        allowed_categories.update(cats)

    filtered = []
    for place in places:
        # Rule 1: Category / interest match
        if place["category"].lower() not in allowed_categories:
            continue

        # Rule 2: Budget constraint
        if place["cost"] > budget_limit:
            continue

        # Rule 3: Quality floor
        if place["rating"] < 3.5:
            continue

        filtered.append(place)

    return filtered


def explain_rules(interests: list[str], budget: str) -> list[str]:
    """Return human-readable rule explanations for the UI."""
    budget_limit = config.BUDGET_LIMITS.get(budget.lower(), float("inf"))
    allowed_categories = set()
    for interest in interests:
        cats = INTEREST_CATEGORY_MAP.get(interest.lower(), [interest.lower()])
        allowed_categories.update(cats)

    explanations = [
        f"Rule 1 — Interest Filter: Interests {interests} → categories {sorted(allowed_categories)}",
        f"Rule 2 — Budget Filter: Budget '{budget}' → max entry cost ₹{budget_limit if budget_limit != float('inf') else '∞'}",
        "Rule 3 — Quality Gate: Only places with rating ≥ 3.5 are considered",
    ]
    return explanations

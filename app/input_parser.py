# app/input_parser.py
# ─────────────────────────────────────────────────────────────
# INPUT PARSER
# Converts raw HTTP form data into a clean structured dict
# used by every downstream AI module.
# ─────────────────────────────────────────────────────────────

VALID_INTERESTS = {"history", "nature", "adventure", "culture"}
VALID_BUDGETS   = {"low", "medium", "high"}


def parse_input(raw: dict) -> dict:
    """
    Parse and validate user input.

    Parameters
    ----------
    raw : dict   — form/JSON data from the HTTP request

    Returns
    -------
    dict with keys: city, interests, budget, days
    """
    city = str(raw.get("city", "")).strip().title()
    if not city:
        raise ValueError("City is required.")

    # Interests can be a list (multi-select) or comma-separated string
    raw_interests = raw.get("interests", [])
    if isinstance(raw_interests, str):
        raw_interests = [i.strip() for i in raw_interests.split(",")]
    interests = [i.lower() for i in raw_interests if i.lower() in VALID_INTERESTS]
    if not interests:
        raise ValueError(f"At least one valid interest required: {VALID_INTERESTS}")

    budget = str(raw.get("budget", "low")).strip().lower()
    if budget not in VALID_BUDGETS:
        budget = "low"

    try:
        days = int(raw.get("days", 1))
        days = max(1, min(days, 7))   # Clamp 1–7 days
    except (ValueError, TypeError):
        days = 1

    return {
        "city":      city,
        "interests": interests,
        "budget":    budget,
        "days":      days,
    }

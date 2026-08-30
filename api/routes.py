# api/routes.py — Flask Blueprint with all HTTP endpoints

from flask import Blueprint, request, jsonify, render_template
from app.input_parser          import parse_input
from app.recommendation_engine import generate_recommendations

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    """Serve the main search page."""
    return render_template("index.html")


@bp.route("/recommend", methods=["POST"])
def recommend():
    """
    POST endpoint to get AI recommendations.
    Accepts JSON or form data.
    Returns results page or JSON depending on Accept header.
    """
    # Support both JSON and form submissions
    if request.is_json:
        raw = request.get_json()
    else:
        raw = {
            "city":      request.form.get("city", ""),
            "interests": request.form.getlist("interests"),
            "budget":    request.form.get("budget", "low"),
            "days":      request.form.get("days", 1),
        }

    try:
        preferences = parse_input(raw)
    except ValueError as e:
        if request.is_json:
            return jsonify({"error": str(e)}), 400
        return render_template("index.html", error=str(e))

    result = generate_recommendations(preferences)

    if request.is_json:
        return jsonify(result)

    return render_template("results.html", result=result, preferences=preferences)


@bp.route("/api/cities")
def api_cities():
    """Return list of available cities (for autocomplete)."""
    return jsonify({"cities": ["Pune"]})


@bp.route("/health")
def health():
    return jsonify({"status": "ok", "system": "AI Tourist Recommendation System"})

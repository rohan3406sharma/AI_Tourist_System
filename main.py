# main.py — Entry point for AI Tourist Recommendation System
# Run with: python main.py

import os
import sys

# Ensure project root is on the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
import config
from database.db import init_db
from api.routes  import bp


def create_app() -> Flask:
    """Application factory."""
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )
    app.secret_key = config.SECRET_KEY

    # Register all routes
    app.register_blueprint(bp)

    return app


if __name__ == "__main__":
    # Initialise database and seed knowledge base
    init_db()

    app = create_app()

    print("=" * 60)
    print("  AI-Based Intelligent Tourist Recommendation System")
    print("  Running at http://127.0.0.1:5000")
    print("=" * 60)

    app.run(debug=config.DEBUG, port=5000)

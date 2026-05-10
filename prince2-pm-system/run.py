#!/usr/bin/env python
"""PRINCE2 PM System - Application Entry Point"""

import os
from dotenv import load_dotenv
from backend.app import app, db

load_dotenv()


def print_routes(app):
    """Print all registered Flask routes for debugging"""
    print("\n================ ROUTES REGISTERED ================\n")
    for rule in app.url_map.iter_rules():
        methods = ",".join(rule.methods)
        print(f"{rule}  -->  {methods}")
    print("\n===================================================\n")


if __name__ == "__main__":

    # -----------------------------
    # Initialize Database
    # -----------------------------
    with app.app_context():
        db.create_all()
        print("✅ Database initialized successfully.")

        # Debug: show all routes
        print_routes(app)

    # -----------------------------
    # Add a safe root route dynamically (prevents 404 on "/")
    # -----------------------------
    @app.route("/")
    def home():
        return {
            "status": "PRINCE2 PM System is running",
            "message": "Backend API active",
            "endpoints_hint": "Check terminal for full route list"
        }

    # -----------------------------
    # Server configuration
    # -----------------------------
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_ENV", "").lower() == "development"

    print(f"\n🚀 Starting PRINCE2 PM System on http://{host}:{port}\n")

    # -----------------------------
    # Run Flask App
    # -----------------------------
    app.run(host=host, port=port, debug=debug)

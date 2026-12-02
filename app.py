# creates and configures the Flask app.

import json
import os
import secrets
from datetime import timedelta

from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

from database import close_db, init_db

# Blueprints
from auth import auth_bp
from dashboard import dashboard_bp
from venues import venues_bp
from participants import participants_bp
from arrangements import arrangements_bp
from export_routes import export_bp
from admin import admin_bp
from sharing import sharing_bp


def create_app() -> Flask:
    app = Flask(__name__)
    prod = os.environ.get("APP_ENV") == "production"

    # random fallback is dev only: with 2 gunicorn workers each one would get
    # its own key and logins would randomly fail
    if prod and not os.environ.get("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY must be set when APP_ENV=production")
    app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

    app.config.update(
        SESSION_COOKIE_SAMESITE="Lax",   # only CSRF protection we have, forms have no tokens
        PERMANENT_SESSION_LIFETIME=timedelta(hours=12),
        MAX_CONTENT_LENGTH=2 * 1024 * 1024,   # csv import / json bodies, matches nginx
    )
    if prod:
        # secure cookie needs https, so dev over http keeps working without it
        app.config["SESSION_COOKIE_SECURE"] = True
        # nginx is the only thing that can reach the container, trust one hop
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    app.jinja_env.filters["from_json"] = json.loads

    # for db connection closing
    app.teardown_appcontext(close_db)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(venues_bp)
    app.register_blueprint(participants_bp)
    app.register_blueprint(arrangements_bp)
    app.register_blueprint(export_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(sharing_bp)

    # uptime check
    @app.route("/api/health")
    def health():
        from flask import jsonify
        return jsonify({"status": "ok", "version": "1.0.0"})

    return app


if __name__ == "__main__":
    init_db()
    print("\n  Smart Seating Layout Design and Planner")
    print("  → http://127.0.0.1:5000\n")
    application = create_app()
    application.run(debug=False, port=5000)

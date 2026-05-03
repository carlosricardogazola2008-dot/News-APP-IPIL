from flask import Flask, jsonify
from flask_cors import CORS
from auth import auth_routes
from new_api import news_routes

app = Flask(__name__)

# ── CORS ──────────────────────────────────────────────────────
CORS(app, supports_credentials=True)

# ── BLUEPRINTS ────────────────────────────────────────────────
app.register_blueprint(auth_routes)
app.register_blueprint(news_routes)

# ── OPTIONS (evita erro 404 no preflight) ─────────────────────
@app.route("/", methods=["OPTIONS", "GET"])
@app.route("/<path:path>", methods=["OPTIONS"])
def options_handler(path=None):
    return jsonify({}), 200

# ── START ─────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)

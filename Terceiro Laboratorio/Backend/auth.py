from flask import Blueprint, request, jsonify
import sqlite3
import bcrypt

auth_routes = Blueprint("auth", __name__)

DB = "../database/app.db"


# ---------------- REGISTER ----------------
@auth_routes.route("/register", methods=["POST"])
def register():
    try:
        data = request.json

        name = data.get("name")
        email = data.get("email")
        password = data.get("password")

        if not name or not email or not password:
            return jsonify({"error": "Missing fields"}), 400

        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        # evita duplicados
        exists = cursor.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        if exists:
            conn.close()
            return jsonify({"error": "Email already exists"}), 400

        # 🔥 guardar como string (SQLite é TEXT)
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode("utf-8")

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "User created successfully"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------- LOGIN ----------------
@auth_routes.route("/login", methods=["POST"])
def login():
    try:
        data = request.json

        email = data.get("email")
        password = data.get("password")

        if not email or not password:
            return jsonify({"error": "Missing email or password"}), 400

        conn = sqlite3.connect(DB)
        cursor = conn.cursor()

        user = cursor.execute(
            "SELECT id, name, password FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        conn.close()

        if user is None:
            return jsonify({"error": "User not found"}), 404

        # 🔥 converter string de volta para bytes antes de verificar
        hashed_from_db = user[2].encode("utf-8")

        password_ok = bcrypt.checkpw(password.encode("utf-8"), hashed_from_db)

        if password_ok:
            return jsonify({
                "message": "Login successful",
                "user": user[1],
                "user_id": user[0],
                "user_name": user[1]
            })

        return jsonify({"error": "Wrong password"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500

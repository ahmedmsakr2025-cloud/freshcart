import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, jsonify, request

app = Flask(__name__)

def get_db_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "postgres-headless"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "freshcart"),
        user=os.getenv("DB_USER", "freshcart"),
        password=os.getenv("DB_PASSWORD", ""),
        connect_timeout=3,
    )

@app.route("/healthz", methods=["GET"])
def healthz():
    return jsonify({"status": "ok"}), 200

@app.route("/readyz", methods=["GET"])
def readyz():
    if os.getenv("BREAK_READY", "false").lower() == "true":
        return jsonify({"status": "not ready", "reason": "BREAK_READY enabled"}), 503
    try:
        with get_db_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
        return jsonify({"status": "ready"}), 200
    except Exception as e:
        return jsonify({"status": "not ready", "error": str(e)}), 503

@app.route("/api/info", methods=["GET"])
def info():
    version = os.getenv("APP_VERSION", "1.0.0")
    default_msg = "Welcome to FreshCart v1.1 (Upgraded)!" if version == "1.1.0" else "Welcome to FreshCart!"
    return jsonify({
        "pod_name": os.getenv("POD_NAME", "local"),
        "app_version": version,
        "log_level": os.getenv("LOG_LEVEL", "info"),
        "welcome_message": os.getenv("WELCOME_MESSAGE", default_msg),
    }), 200

@app.route("/api/products", methods=["GET"])
def get_products():
    with get_db_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, name, price FROM products ORDER BY id;")
            return jsonify(cur.fetchall()), 200

@app.route("/api/orders", methods=["GET", "POST"])
def orders():
    with get_db_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            if request.method == "POST":
                data = request.get_json(force=True)
                cur.execute(
                    "INSERT INTO orders (product_id, quantity) VALUES (%s, %s) RETURNING id, product_id, quantity, created_at;",
                    (data.get("product_id", 1), data.get("quantity", 1)),
                )
                row = cur.fetchone()
                conn.commit()
                return jsonify(row), 201
            cur.execute("SELECT id, product_id, quantity, created_at FROM orders ORDER BY id DESC;")
            return jsonify(cur.fetchall()), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

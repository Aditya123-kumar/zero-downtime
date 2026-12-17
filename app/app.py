
from flask import Flask, jsonify
import os
import socket
import psycopg2
import psycopg2.extras

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "v1")
COLOR = os.getenv("APP_COLOR", "blue")


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "postgres"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME", "demoapp"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD", "localdev123")
    )


@app.route("/")
def home():
    return jsonify({
        "application": "Zero Downtime Demo",
        "version": VERSION,
        "environment": COLOR,
        "hostname": socket.gethostname(),
        "message": "Application is running"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "version": VERSION}), 200


@app.route("/version")
def version():
    return jsonify({"version": VERSION, "color": COLOR})


@app.route("/employees")
def employees():
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        cur.execute("SELECT id, name, email FROM employees ORDER BY id")
        data = cur.fetchall()

        cur.close()
        conn.close()

        return jsonify({
            "version": VERSION,
            "employees": data
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

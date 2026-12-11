"""HotelOps starter application.

Small on purpose. The learner supplies the infrastructure: database, proxy,
TLS, monitoring and backups. This code only needs two things from its
environment: DATABASE_URL and PORT.
"""

import os
from datetime import date

import psycopg
from flask import Flask, jsonify, request

app = Flask(__name__)
DATABASE_URL = os.environ.get("DATABASE_URL", "")


def connect() -> psycopg.Connection:
    return psycopg.connect(DATABASE_URL, autocommit=True, connect_timeout=3)


@app.get("/health")
def health():
    """Liveness only. No database access, so it stays fast and honest."""
    return jsonify(status="ok", service="hotelops", version="0.1.0")


@app.get("/ready")
def ready():
    """Readiness. Fails with 503 when the database is unreachable."""
    try:
        with connect() as conn:
            conn.execute("select 1")
    except Exception:
        return jsonify(status="unavailable", database="down"), 503
    return jsonify(status="ok", database="up")


@app.get("/rooms")
def rooms():
    with connect() as conn:
        rows = conn.execute(
            "select id, name, capacity, price_per_night from rooms order by id"
        ).fetchall()
    return jsonify(
        rooms=[
            dict(id=r[0], name=r[1], capacity=r[2], price_per_night=float(r[3]))
            for r in rows
        ]
    )


@app.get("/bookings")
def bookings():
    with connect() as conn:
        rows = conn.execute(
            "select id, room_id, guest_name, check_in, check_out from bookings order by id"
        ).fetchall()
    return jsonify(
        bookings=[
            dict(
                id=r[0],
                room_id=r[1],
                guest_name=r[2],
                check_in=str(r[3]),
                check_out=str(r[4]),
            )
            for r in rows
        ]
    )


@app.post("/bookings")
def create_booking():
    body = request.get_json(silent=True) or {}
    missing = [k for k in ("room_id", "guest_name", "check_in", "check_out") if k not in body]
    if missing:
        return jsonify(error="missing fields", fields=missing), 400

    try:
        check_in = date.fromisoformat(body["check_in"])
        check_out = date.fromisoformat(body["check_out"])
    except ValueError:
        return jsonify(error="dates must be YYYY-MM-DD"), 400

    if check_out <= check_in:
        return jsonify(error="check_out must be after check_in"), 400

    with connect() as conn:
        row = conn.execute(
            "insert into bookings (room_id, guest_name, check_in, check_out) "
            "values (%s, %s, %s, %s) returning id",
            (body["room_id"], body["guest_name"], check_in, check_out),
        ).fetchone()

    return jsonify(id=row[0], status="created"), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))

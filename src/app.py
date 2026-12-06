"""Starter Flask API for the Smart Train Route Management System.

Uses stored MySQL prototype data only; no live railway feed is connected."""
import hmac
import os
from decimal import Decimal

import mysql.connector
from flask import Flask, jsonify, request
from mysql.connector import Error

app = Flask(__name__)

def connect_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "train_route_db"),
    )

def fetch_all(sql, params=()):
    connection = connect_db()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(sql, params)
        return [
            {key: float(value) if isinstance(value, Decimal) else value
             for key, value in row.items()}
            for row in cursor.fetchall()
        ]
    finally:
        connection.close()

def is_admin():
    expected = os.getenv("ADMIN_API_KEY", "")
    supplied = request.headers.get("X-Admin-Key", "")
    return bool(expected) and hmac.compare_digest(expected, supplied)

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "train-route-api"})

@app.get("/api/stations")
def stations():
    query = request.args.get("q", "").strip()
    try:
        items = fetch_all(
            "SELECT station_id, station_name, location FROM Station "
            "WHERE (%s = '' OR station_name LIKE CONCAT('%%', %s, '%%')) "
            "ORDER BY station_name", (query, query),
        )
        return jsonify({"items": items})
    except Error:
        app.logger.exception("Station query failed")
        return jsonify({"error": "database_unavailable"}), 503

@app.get("/api/trains/search")
def search_trains():
    source = request.args.get("source", "").strip()
    destination = request.args.get("destination", "").strip()
    if not source or not destination:
        return jsonify({"error": "source_and_destination_required"}), 400
    if source.casefold() == destination.casefold():
        return jsonify({"error": "source_and_destination_must_differ"}), 400
    sql = """SELECT t.train_id, t.train_name, t.train_number, r.route_id,
                    r.duration_minutes, r.fare_amount,
                    src.station_name AS source_station,
                    dst.station_name AS destination_station
             FROM Route r JOIN Train t ON t.train_id = r.train_id
             JOIN RouteStop src_stop ON src_stop.route_id = r.route_id
             JOIN Station src ON src.station_id = src_stop.station_id
             JOIN RouteStop dst_stop ON dst_stop.route_id = r.route_id
             JOIN Station dst ON dst.station_id = dst_stop.station_id
             WHERE LOWER(src.station_name) = LOWER(%s)
               AND LOWER(dst.station_name) = LOWER(%s)
               AND src_stop.station_order < dst_stop.station_order
             ORDER BY r.duration_minutes, r.fare_amount"""
    try:
        items = fetch_all(sql, (source, destination))
        fastest = min(items, key=lambda x: x["duration_minutes"] or float("inf"), default=None)
        priced = [x for x in items if x["fare_amount"] is not None]
        cheapest = min(priced, key=lambda x: x["fare_amount"], default=None)
        return jsonify({
            "items": items,
            "recommendations": {
                "fastest_train_id": fastest["train_id"] if fastest else None,
                "lowest_fare_train_id": cheapest["train_id"] if cheapest else None,
                "best_overall": None,
                "note": "A best-overall weighting rule is not defined in the report.",
            },
            "running_status_note": "No live data feed is connected.",
        })
    except Error:
        app.logger.exception("Train search failed")
        return jsonify({"error": "database_unavailable"}), 503

@app.get("/api/trains/<int:train_id>/route")
def train_route(train_id):
    sql = """SELECT rs.station_order, s.station_id, s.station_name, rs.distance_km
             FROM RouteStop rs JOIN Station s ON s.station_id = rs.station_id
             JOIN Route r ON r.route_id = rs.route_id
             WHERE r.train_id = %s ORDER BY rs.station_order"""
    try:
        return jsonify({"train_id": train_id, "stops": fetch_all(sql, (train_id,))})
    except Error:
        app.logger.exception("Route query failed")
        return jsonify({"error": "database_unavailable"}), 503

@app.get("/api/trains/<int:train_id>/status")
def train_status(train_id):
    sql = """SELECT rs.current_station, s.station_name AS current_station_name,
                    rs.delay_minutes, rs.updated_at
             FROM RunningStatus rs LEFT JOIN Station s
               ON s.station_id = rs.current_station
             WHERE rs.train_id = %s ORDER BY rs.updated_at DESC LIMIT 1"""
    try:
        rows = fetch_all(sql, (train_id,))
        if not rows:
            return jsonify({"train_id": train_id, "available": False,
                            "message": "No stored status is available; no live feed is connected."})
        return jsonify({"train_id": train_id, "available": True, "status": rows[0]})
    except Error:
        app.logger.exception("Status query failed")
        return jsonify({"error": "database_unavailable"}), 503

@app.post("/api/admin/stations")
def add_station():
    if not is_admin():
        return jsonify({"error": "unauthorized"}), 401
    body = request.get_json(silent=True) or {}
    name = str(body.get("station_name", "")).strip()
    location = str(body.get("location", "")).strip()
    if not name:
        return jsonify({"error": "station_name_required"}), 400
    connection = None
    try:
        connection = connect_db()
        cursor = connection.cursor()
        cursor.execute("INSERT INTO Station (station_name, location) VALUES (%s, %s)",
                       (name, location or None))
        connection.commit()
        return jsonify({"station_id": cursor.lastrowid, "station_name": name}), 201
    except Error:
        app.logger.exception("Station insert failed")
        return jsonify({"error": "database_unavailable"}), 503
    finally:
        if connection:
            connection.close()

@app.errorhandler(404)
def not_found(_error):
    return jsonify({"error": "not_found"}), 404

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=False)

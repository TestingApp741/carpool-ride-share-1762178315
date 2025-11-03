from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory sample data to simulate backend behavior for quick testing
users = [
    {"id": 1, "username": "alice", "email": "alice@example.com"},
    {"id": 2, "username": "bob", "email": "bob@example.com"},
]

rides = [
    {
        "id": 1,
        "driver_id": 1,
        "origin": "Downtown",
        "destination": "Airport",
        "departure_time": "2024-06-01T08:00:00",
        "available_seats": 3,
        "vehicle_type": "Sedan",
        "preferences": {"smoking": False, "pets": False},
    },
    {
        "id": 2,
        "driver_id": 2,
        "origin": "University",
        "destination": "Downtown",
        "departure_time": "2024-06-01T09:30:00",
        "available_seats": 2,
        "vehicle_type": "SUV",
        "preferences": {"smoking": False, "pets": True},
    },
]


@app.route("/")
def index():
    return jsonify(
        {
            "message": "Welcome to the Carpool Mobile Backend API",
            "version": "0.1.0",
            "routes": ["/rides", "/users"],
        }
    )


@app.route("/rides", methods=["GET"])
def list_rides():
    """
    List available rides with optional filtering by origin, destination, and departure_time.
    Query parameters:
    - origin: filter rides by origin location (case-insensitive substring match)
    - destination: filter rides by destination location (case-insensitive substring match)
    - departure_time: ISO8601 datetime string to filter rides departing on or after this time
    """
    origin_filter = request.args.get("origin", "").lower()
    destination_filter = request.args.get("destination", "").lower()
    departure_time_filter = request.args.get("departure_time")

    filtered_rides = rides

    if origin_filter:
        filtered_rides = [
            r for r in filtered_rides if origin_filter in r["origin"].lower()
        ]
    if destination_filter:
        filtered_rides = [
            r for r in filtered_rides if destination_filter in r["destination"].lower()
        ]
    if departure_time_filter:
        try:
            dt_filter = datetime.fromisoformat(departure_time_filter)
            filtered_rides = [
                r
                for r in filtered_rides
                if datetime.fromisoformat(r["departure_time"]) >= dt_filter
            ]
        except ValueError:
            return (
                jsonify({"error": "Invalid departure_time format. Use ISO8601."}),
                400,
            )

    return jsonify({"rides": filtered_rides})


@app.route("/users", methods=["GET"])
def list_users():
    """
    Return a list of registered users.
    """
    return jsonify({"users": users})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Sample data: State -> District -> Mandal -> {rate, lat, lon}
DATA = {
    "Andhra Pradesh": {
        "Krishna": {
            "Vijayawada Urban": {"rate": 18000.00, "lat": 16.5062, "lon": 80.6480},
            "Vijayawada Rural": {"rate": 9500.00,  "lat": 16.5800, "lon": 80.7000},
            "Gannavaram":       {"rate": 7200.00,  "lat": 16.5400, "lon": 80.8050},
        },
        "Guntur": {
            "Guntur East":  {"rate": 12000.00, "lat": 16.3067, "lon": 80.4365},
            "Tadepalli":    {"rate": 15000.00, "lat": 16.4800, "lon": 80.6000},
        },
    },
    "Telangana": {
        "Hyderabad": {
            "Secunderabad": {"rate": 35000.00, "lat": 17.4399, "lon": 78.4983},
            "Charminar":    {"rate": 22000.00, "lat": 17.3616, "lon": 78.4747},
        },
        "Ranga Reddy": {
            "Gachibowli": {"rate": 45000.00, "lat": 17.4400, "lon": 78.3489},
        },
    },
}


@app.route("/")
def index():
    return render_template("index.html", states=list(DATA.keys()))


@app.route("/api/districts")
def get_districts():
    state = request.args.get("state")
    return jsonify(list(DATA.get(state, {}).keys()))


@app.route("/api/mandals")
def get_mandals():
    state = request.args.get("state")
    district = request.args.get("district")
    return jsonify(list(DATA.get(state, {}).get(district, {}).keys()))


@app.route("/api/rate")
def get_rate():
    state = request.args.get("state")
    district = request.args.get("district")
    mandal = request.args.get("mandal")
    info = DATA.get(state, {}).get(district, {}).get(mandal)
    if info:
        return jsonify(info)
    return jsonify({"error": "Not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
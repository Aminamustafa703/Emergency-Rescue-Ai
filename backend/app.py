import joblib
from flask import Flask, jsonify, request

import database
from data import CRITICAL_PHRASES, NODES, ROADS, SERVICE_FOR_TYPE, STATIONS
from search import nearest_station, road_id

app = Flask(__name__)
models = joblib.load("model.pkl")
database.create_table()


def bad_request(message):
    return jsonify({"message": message}), 400


def predict(model, text):
    scores = model.predict_proba([text])[0]
    best = scores.argmax()
    return str(model.classes_[best]), float(scores[best])


def classify(text, chosen_type):
    known_words = models["type"][0].transform([text]).nnz
    kind, confidence = predict(models["type"], text)

    if chosen_type:
        kind = chosen_type
    elif known_words == 0 or confidence < 0.5:
        return None

    priority, sure = predict(models["priority"], text)
    reason = "Predicted by the model"
    if known_words == 0 or (sure < 0.6 and priority in ["Medium", "Low"]):
        priority = "High"
        reason = "Safety rule: the model was not sure, so priority was raised"

    for phrase in CRITICAL_PHRASES:
        if phrase in text.lower():
            priority = "Critical"
            reason = 'Safety rule: the report says "' + phrase + '"'
            break

    return {"type": kind, "priority": priority, "reason": reason}


def read_blocked(value):
    if not isinstance(value, list):
        return []
    return [item for item in value if isinstance(item, str)]


@app.route("/api/map")
def city_map():
    places = [{"name": name, "x": NODES[name][0], "y": NODES[name][1]} for name in NODES]
    roads = [{"id": road_id(a, b), "from": a, "to": b, "traffic": traffic} for a, b, traffic in ROADS]
    return jsonify({"places": places, "roads": roads, "stations": STATIONS, "types": list(SERVICE_FOR_TYPE)})


@app.route("/api/incidents")
def incidents():
    return jsonify(database.get_incidents())


@app.route("/api/incidents", methods=["POST"])
def report_incident():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return bad_request("Send the data as JSON.")

    report = data.get("report")
    location = data.get("location")
    chosen_type = data.get("type", "")

    if not isinstance(report, str) or len(report.strip()) < 5 or len(report) > 300:
        return bad_request("Describe the emergency in 5 to 300 characters.")
    if not isinstance(location, str) or location not in NODES:
        return bad_request("Choose a location from the list.")
    if chosen_type != "" and chosen_type not in list(SERVICE_FOR_TYPE):
        return bad_request("Choose a valid emergency type.")

    result = classify(report.strip(), chosen_type)
    if result is None:
        urgent = any(phrase in report.lower() for phrase in CRITICAL_PHRASES)
        warning = "This sounds critical. " if urgent else ""
        return bad_request(warning + "The system could not tell the type. Choose the type yourself and send again.")

    database.add_incident(report.strip(), location, result["type"], result["priority"])
    newest = max(database.get_incidents(), key=lambda item: item["id"])
    return jsonify({"incident": newest, "reason": result["reason"]})


@app.route("/api/route", methods=["POST"])
def find_route():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("id"), int):
        return bad_request("Choose an incident.")

    incident = database.get_incident(data["id"])
    if incident is None:
        return bad_request("That incident no longer exists.")

    service = SERVICE_FOR_TYPE[incident["type"]]
    route = nearest_station(STATIONS[service], incident["location"], read_blocked(data.get("blocked")))
    if route is None:
        return bad_request("No open road reaches this location. Reopen a road.")

    return jsonify({"service": service, "station": route["path"][0], "path": route["path"],
                    "minutes": round(route["minutes"]), "explored": route["explored"]})


@app.route("/api/incidents/<int:incident_id>", methods=["DELETE"])
def resolve(incident_id):
    database.resolve_incident(incident_id)
    return jsonify(database.get_incidents())


if __name__ == "__main__":
    app.run(port=5000)

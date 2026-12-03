import json
from pathlib import Path
from flask import Flask, jsonify, request

DATA_DIR = Path(__file__).resolve().parent / "database" / "data"
dealerships = json.loads(
    (DATA_DIR / "dealerships.json").read_text(encoding="utf-8")
)["dealerships"]
reviews = json.loads(
    (DATA_DIR / "reviews.json").read_text(encoding="utf-8")
)["reviews"]

app = Flask("DealershipsAPI")


@app.get("/")
def home():
    return "Welcome to the Mongoose API"


@app.get("/fetchReviews")
def fetch_reviews():
    return jsonify(reviews)


@app.get("/fetchReviews/dealer/<int:dealer_id>")
def fetch_reviews_by_dealer(dealer_id):
    return jsonify(
        [r for r in reviews if int(r["dealership"]) == dealer_id]
    )


@app.get("/fetchDealers")
def fetch_dealers():
    return jsonify(dealerships)


@app.get("/fetchDealers/<state>")
def fetch_dealers_by_state(state):
    return jsonify(
        [d for d in dealerships if d["state"].lower() == state.lower()]
    )


@app.get("/fetchDealer/<int:dealer_id>")
def fetch_dealer_by_id(dealer_id):
    return jsonify([d for d in dealerships if int(d["id"]) == dealer_id])


@app.post("/insert_review")
def insert_review():
    data = request.get_json(force=True)
    new_id = max((int(r["id"]) for r in reviews), default=0) + 1
    item = {
        "id": new_id,
        "name": data.get("name", ""),
        "dealership": int(data.get("dealership", 0)),
        "review": data.get("review", ""),
        "purchase": bool(data.get("purchase", True)),
        "purchase_date": data.get("purchase_date", ""),
        "car_make": data.get("car_make", ""),
        "car_model": data.get("car_model", ""),
        "car_year": int(data.get("car_year", 2023)),
    }
    reviews.append(item)
    return jsonify(item)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3030, debug=False)

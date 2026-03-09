from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

# ===============================
# Load Model
# ===============================
try:
    with open("model/model.pkl", "rb") as f:
        data = pickle.load(f)
        model = data["model"]
        avg_lag = data["avg_lag"]
        avg_roll = data["avg_roll"]
except:
    model = None

# ===============================
# Routes
# ===============================
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not found"}), 500

    try:
        req = request.get_json()

        year = int(req["year"])
        month = int(req["month"])

        features = np.array([[year, month, avg_lag, avg_roll]])

        prediction = model.predict(features)[0]

        return jsonify({
            "prediction": round(float(prediction), 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
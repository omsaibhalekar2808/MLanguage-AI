import os
import numpy as np
import joblib

from pathlib import Path
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

print("Loading trained model...", flush=True)

saved_data = joblib.load(BASE_DIR / "model.joblib")

model = saved_data["model"]

vectorizer = saved_data["vectorizer"]

accuracy = saved_data["accuracy"]

print("Model Accuracy:", round(accuracy * 100, 2), "%", flush=True)

print("Supported Languages:", len(model.classes_), flush=True)

print("Model loaded successfully!", flush=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    received_data = request.get_json(silent=True)

    if not isinstance(received_data, dict):
        return jsonify({"error": "Invalid JSON request."}), 400

    user_input = received_data.get("text", "")

    if not isinstance(user_input, str):
        return jsonify({"error": "Invalid text."}), 400

    user_input = user_input.strip()

    if not user_input:
        return jsonify({"error": "Please enter some text."}), 400

    if len(user_input) > 5000:
        return jsonify({"error": "Maximum 5000 characters allowed."}), 400

    if not any(char.isalpha() for char in user_input):
        return jsonify({"error": "Please enter valid text containing letters."}), 400

    user_input_vectorized = vectorizer.transform([user_input])

    if user_input_vectorized.nnz == 0:
        return jsonify({"error": "Not enough recognizable text. Try a longer sentence."}), 400

    predicted_language = model.predict(user_input_vectorized)[0]

    probabilities = model.predict_proba( user_input_vectorized)[0]

    confidence = round(float(np.max(probabilities)) * 100, 2)

    top_indices = np.argsort(probabilities)[::-1][:3]

    matches = []

    for i in top_indices:
        matches.append({
            "language": str(model.classes_[i]),
            "confidence": round(
                float(probabilities[i]) * 100, 2
            )
        })

    return jsonify({
        "language": str(predicted_language),
        "confidence": confidence,
        "matches": matches
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )

import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from pathlib import Path
import os

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

data = pd.read_csv(BASE_DIR / "language.csv")

data = data.dropna(subset=["Text", "language"])

data["language"] = data["language"].replace({"Portugese": "Portuguese","Pushto": "Pashto"})

data = data.drop_duplicates()

x = np.array(data["Text"])
y = np.array(data["language"])

x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.33,random_state=42)

vectorizer = CountVectorizer(analyzer="char",ngram_range=(1, 3),max_features=150000)

x_train_vectorized = vectorizer.fit_transform(x_train)
x_test_vectorized = vectorizer.transform(x_test)

model = MultinomialNB()

model.fit(x_train_vectorized, y_train)

accuracy = model.score(x_test_vectorized, y_test)
print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("Supported Languages:", len(model.classes_))

print("Model trained successfully!")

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

    probabilities = model.predict_proba(user_input_vectorized)[0]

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
import numpy as np
import pandas as pd
import joblib

from pathlib import Path
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

BASE_DIR = Path(__file__).resolve().parent

print("Loading dataset...")

data = pd.read_csv(BASE_DIR / "language.csv")

data = data.dropna(subset=["Text", "language"])

data["language"] = data["language"].replace({
    "Portugese": "Portuguese",
    "Pushto": "Pashto"
})

data = data.drop_duplicates()

x = np.array(data["Text"])
y = np.array(data["language"])

x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.33,
    random_state=42
)

print("Vectorizing text...")

vectorizer = CountVectorizer(
    analyzer="char",
    ngram_range=(1, 3),
    max_features=150000
)

x_train_vectorized = vectorizer.fit_transform(x_train)

x_test_vectorized = vectorizer.transform(x_test)

print("Training model...")

model = MultinomialNB()

model.fit(x_train_vectorized, y_train)

accuracy = model.score(x_test_vectorized, y_test)

print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("Supported Languages:", len(model.classes_))

print("Saving trained model...")

joblib.dump(
    {
        "model": model,
        "vectorizer": vectorizer,
        "accuracy": accuracy
    },
    BASE_DIR / "model.joblib",
    compress=3
)

print("Model saved successfully!")

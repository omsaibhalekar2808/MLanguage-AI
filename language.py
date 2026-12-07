import sys
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

data = pd.read_csv(BASE_DIR / "language.csv")

data = data.dropna(subset=["Text", "language"])

data["language"] = data["language"].replace({"Portugese": "Portuguese","Pushto": "Pashto"})

data = data.drop_duplicates()

x = np.array(data["Text"])
y = np.array(data["language"])

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)

vectorizer = CountVectorizer(analyzer="char",ngram_range=(1, 3),max_features=150000)

x_train_vectorized = vectorizer.fit_transform(x_train)
x_test_vectorized = vectorizer.transform(x_test)

model = MultinomialNB()
model.fit(x_train_vectorized, y_train)
accuracy = model.score(x_test_vectorized, y_test)

print("Model Accuracy:", round(accuracy * 100, 2), "%")
print("Supported Languages:", len(model.classes_))
print("Model trained successfully!")

user_input = input("\nEnter text to detect language (or 'exit' to quit): ").strip()

if user_input.lower() == "exit":
    print("MLanguage AI closed.")
    sys.exit(0)

if not user_input:
    print("Error: Please enter some text.")
    sys.exit(1)

if len(user_input) > 5000:
    print("Error: Maximum 5000 characters allowed.")
    sys.exit(1)

if not any(char.isalpha() for char in user_input):
    print("Error: Please enter valid text containing letters.")
    sys.exit(1)

user_input_vectorized = vectorizer.transform([user_input])

if user_input_vectorized.nnz == 0:
    print("Error: Not enough recognizable text.")
    sys.exit(1)

predicted_language = model.predict(user_input_vectorized)[0]

probabilities = model.predict_proba(user_input_vectorized)[0]

confidence = round(float(np.max(probabilities)) * 100, 2)

print("\nPredicted Language:", predicted_language)

print("Confidence:", confidence, "%")

top_indices = np.argsort(probabilities)[::-1][:3]
print("\nTop 3 Language Predictions:")

for i in top_indices:
    print(model.classes_[i],":",round(float(probabilities[i]) * 100, 2),"%")
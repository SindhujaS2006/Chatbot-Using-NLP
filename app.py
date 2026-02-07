from flask import Flask, render_template, request, jsonify
import json
import random
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# Load intents
with open("intents.json") as file:
    data = json.load(file)

patterns = []
tags = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern.lower())
        tags.append(intent["tag"])

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(patterns)

labels = list(set(tags))
y = np.array([labels.index(tag) for tag in tags])

model = MultinomialNB()
model.fit(X, y)

def get_response(user_input):
    user_vector = vectorizer.transform([user_input])
    probs = model.predict_proba(user_vector)[0]

    # LOWER threshold (important)
    if max(probs) < 0.05:
        return "Sorry, I didn't understand that 😅"

    tag = labels[model.predict(user_vector)[0]]

    for intent in data["intents"]:
        if intent["tag"] == tag:
            return random.choice(intent["responses"])


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"].lower()
    reply = get_response(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)

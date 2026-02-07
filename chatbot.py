import json
import random
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load intents
with open("intents.json") as file:
    data = json.load(file)

patterns = []
tags = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern.lower())
        tags.append(intent["tag"])

# Vectorization (NO NLTK)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(patterns)

labels = list(set(tags))
y = [labels.index(tag) for tag in tags]

# Train model
model = MultinomialNB()
model.fit(X, y)

print("🤖 Chatbot is ready! Type 'exit' to stop.\n")

# Chat loop
while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Bot: Goodbye! 👋")
        break

    user_vector = vectorizer.transform([user_input])
    prediction = model.predict(user_vector)[0]
    tag = labels[prediction]

    for intent in data["intents"]:
        if intent["tag"] == tag:
            print("Bot:", random.choice(intent["responses"]))

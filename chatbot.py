import json
import random
import string
import traceback

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import MultinomialNB

# Load training data
with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

patterns = []
tags = []
responses_by_tag = {}

# Extract patterns and tags
for intent in data["intents"]:
    tag = intent["tag"]
    for pattern in intent["patterns"]:
        patterns.append(pattern.lower())
        tags.append(tag)
    responses_by_tag[tag] = intent["responses"]

# Vectorize the patterns
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(patterns)

# Encode the tags
encoder = LabelEncoder()
y = encoder.fit_transform(tags)

# Train model
model = MultinomialNB()
model.fit(X, y)

# Fallback responses
fallback_responses = [
    "Hmm, I didn't understand that.",
    "Can you rephrase it?",
    "I'm still learning. 🤖",
    "Not sure what you mean..."
]

# Predict class from input
def predict_class(user_input):
    user_input = user_input.lower().translate(str.maketrans('', '', string.punctuation))
    input_vector = vectorizer.transform([user_input])
    if input_vector.nnz == 0:
        return None
    predicted = model.predict(input_vector)[0]
    tag = encoder.inverse_transform([predicted])[0]

    # Optional: Confidence check
    proba = model.predict_proba(input_vector)
    confidence = max(proba[0])
    if confidence < 0.4:
        return None
    return tag

# Get response based on predicted tag
def get_response(tag):
    if tag in responses_by_tag:
        return random.choice(responses_by_tag[tag])
    return random.choice(fallback_responses)

# Log unknown inputs
def log_unknown_input(user_input):
    with open("unknown_inputs.txt", "a", encoding="utf-8") as f:
        f.write(user_input + "\n")

# Chat loop
print("Chatbot 🤖: Hello! Type 'exit' to stop chatting.")
while True:
    try:
        user_input = input("You: ").strip()
        if user_input.lower() == "exit":
            print("Chatbot 🤖: Bye! 👋")
            break
        if not user_input:
            print("Chatbot 🤖: Please type something.")
            continue

        tag = predict_class(user_input)

        if tag:
            response = get_response(tag)
        else:
            response = random.choice(fallback_responses)
            log_unknown_input(user_input)

        print(f"Chatbot 🤖: {response}")

    except (EOFError, KeyboardInterrupt):
        break
    except Exception as e:
        print("Chatbot 🤖: Oops! Something went wrong.")
        print("Error details:")
        traceback.print_exc()

import json
import random
import re
from datetime import datetime
from flask import Flask, abort, jsonify, request, send_from_directory, session

app = Flask(__name__)
app.secret_key = "replace-this-with-a-secure-secret"
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# Load intents from the JSON file
with open("intents.json", "r", encoding="utf-8") as file:
    intent_data = json.load(file)

intents = intent_data.get("intents", [])

# Simple list of Urdu characters for language detection
urdu_chars = set("ابتجحخدذرزسشصضطظعغفقڪگلمنوهیءٔڈں")

# Store the last 3 user messages for context-aware replies
MAX_CONTEXT = 3


def preprocess_text(text):
    """Lowercase the text and remove punctuation for easier matching."""
    text = text.lower()
    text = re.sub(r"[^\w\s\u0600-\u06FF]+", " ", text)
    return text.strip()


def detect_language(text):
    """Detect English or Urdu based on characters in the input."""
    if any(char in urdu_chars for char in text):
        return "ur"
    return "en"


def find_best_intent(message):
    """Match the cleaned message to one of the predefined intents."""
    best_intent = None
    best_score = 0
    message_words = set(message.split())

    for intent in intents:
        patterns = intent.get("patterns", [])
        if not patterns:
            continue

        score = 0
        for pattern in patterns:
            pattern_words = set(preprocess_text(pattern).split())
            if message_words & pattern_words:
                score += 1

        if score > best_score:
            best_score = score
            best_intent = intent

    return best_intent if best_score > 0 else None


def generate_reply(intent, language):
    """Pick a random response from matched intent or fallback."""
    if intent is None:
        fallback_intent = next((item for item in intents if item.get("tag") == "fallback"), None)
        return random.choice(fallback_intent.get("responses", ["Sorry, I couldn't understand that."]))

    if intent.get("language") != language and language == "ur":
        urdu_intent = next(
            (item for item in intents if item.get("language") == "ur" and item.get("tag") == intent.get("tag")),
            None,
        )
        if urdu_intent is not None:
            intent = urdu_intent

    responses = intent.get("responses", [])
    return random.choice(responses) if responses else "I'm here to help."


def add_to_context(user_message):
    """Keep the last few user messages in session context."""
    history = session.get("context", [])
    history.append(user_message)
    session["context"] = history[-MAX_CONTEXT:]


def build_context_reply(user_message):
    """Use context to create a slightly richer response if needed."""
    history = session.get("context", [])
    lower_message = user_message.lower()

    if len(history) >= 2 and "fees" in lower_message:
        return "I see you're asking about fees again. Our fee structure varies by program, so let me know which course you want details for."

    if len(history) >= 2 and "admission" in lower_message:
        return "For admission, make sure you have your academic records ready. If you need the deadline, I can provide that too."

    if len(history) >= 2 and any(term in lower_message for term in ["medicine", "medical", "doctor", "symptoms", "health", "دوائی", "صحت", "ڈاکٹر"]):
        return "I understand you're checking medical information again. For urgent health concerns, please visit a licensed health professional or our campus clinic."

    if len(history) >= 2 and any(term in lower_message for term in ["library", "book", "books", "borrow", "کتاب", "لائبریری", "ادھار"]):
        return "You can ask me about library books, borrowing rules, or available study materials. Let me know the subject or title you need."

    return None


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True, silent=True)
    user_message = data.get("message", "").strip() if isinstance(data, dict) else ""

    if not user_message:
        return jsonify({"reply": "Please enter a message so I can help."}), 400

    add_to_context(user_message)
    cleaned_message = preprocess_text(user_message)
    language = detect_language(user_message)

    intent = find_best_intent(cleaned_message)
    context_reply = build_context_reply(cleaned_message)

    if context_reply:
        reply = context_reply
    else:
        reply = generate_reply(intent, language)

    response = {
        "reply": reply,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "context": session.get("context", []),
    }
    return jsonify(response)


@app.route("/", methods=["GET"])
def home():
    return send_from_directory('.', 'index.html')


@app.route('/favicon.ico')
def favicon():
    # Return no content for favicon requests to avoid 404 log noise.
    return ('', 204)


@app.route('/<path:resource>')
def static_resource(resource):
    if resource in {'style.css', 'script.js'}:
        return send_from_directory('.', resource)
    abort(404)


if __name__ == "__main__":
    app.run(debug=True, port=5000)

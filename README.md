# AI Chat Boat

A modern, responsive chatbot web application built with HTML, CSS, JavaScript, and Python Flask.

## 🚀 Features

- Clean dark chat UI with left/right conversation bubbles
- Smooth scrolling and fade-in message animation
- "Bot is typing..." indicator for a realistic experience
- Timestamped messages for both user and bot
- Responsive layout for desktop and mobile
- Intent-based chatbot logic using predefined `intents.json`
- Basic NLP preprocessing and keyword matching
- Context memory for the last 3 user messages
- English and Urdu support for key intents
- Medical assistant and library assistant capabilities

## 📁 Project Structure

- `index.html` — chat interface layout
- `style.css` — all UI styles and responsive design
- `script.js` — frontend chat behavior and API calls
- `app.py` — Flask backend with `/chat` endpoint
- `intents.json` — predefined intent patterns and responses
- `requirements.txt` — Python dependencies
- `.gitignore` — ignores Python cache and virtual environment files

## 💻 Installation

1. Activate your virtual environment:
   ```bash
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the Flask backend:
   ```bash
   python app.py
   ```

4. Open the app in your browser:
   ```text
   http://127.0.0.1:5000/
   ```

## 🧠 How It Works

- The frontend sends user messages to the backend at `/chat`.
- The backend reads `intents.json`, preprocesses user input, and finds a matching intent.
- Responses are generated from the selected intent or fallback answers.
- Recent messages are stored in session context to improve follow-up replies.

## ✨ Sample Questions

- `How can I apply for admission?`
- `What are the library hours?`
- `Do you have books on AI?`
- `I need medical advice for a headache.`
- `مجھے دوائی کے بارے میں بتائیں`

## 📌 Notes

- This chatbot is ideal for university-level demos and projects.
- It is not a substitute for professional medical or legal advice.
- The backend includes basic Urdu detection and multilingual replies.

## 📦 Recommended Improvements

- Add a database for real book inventory and medical topics
- Improve NLP with spaCy or transformer-based models
- Add user authentication or chat history persistence
- Enhance design with animation and voice support

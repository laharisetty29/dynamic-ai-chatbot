# Dynamic AI Chatbot (GPT/Gemini-powered)

A full-stack conversational AI web app: Flask backend + vanilla JS/HTML/CSS
frontend, powered by Google's Gemini language model.

## Project Structure
```
DynamicAIChatbot/
├── server.py           # Flask backend – chat API, session memory
├── run.py              # optional one-command launcher (opens browser)
├── requirements.txt     # Python dependencies
├── .env.example         # template for your API key (copy to .env)
├── static/
│   ├── index.html       # chat UI, analytics dashboard, settings panel
│   ├── style.css
│   └── app.js
└── README.md
```

## How it maps to the project brief

| Brief requirement                     | Where it lives |
|----------------------------------------|-----------------|
| NLP understanding / contextual memory  | `server.py` sends the last few turns per session to Gemini, so it remembers context |
| AI-powered response generation (GPT-based) | `/chat` route calls the Gemini `generateContent` API |
| Sentiment / emotion detection           | Client-side sentiment tagging in `app.js`, shown per message and in the analytics tab |
| Smart analytics dashboard               | `index.html`/`app.js` — Chart.js dashboard: message counts, response time, sentiment trend |
| Multi-platform / API-based architecture | `/chat` is a plain REST endpoint — easy to call from Slack/Telegram/WhatsApp bots later |
| Error handling & fallback responses     | `server.py` catches timeouts/network errors; `app.js` shows friendly fallback text |

Reinforcement-learning "self-learning" and true multi-platform deployment are
listed as **future enhancements** in the brief — for a course project, the
above is what's realistically implementable and is what's included here.

## Setup Instructions

### 1. Get a free Gemini API key
Go to https://aistudio.google.com/app/apikey, sign in with Google, and
click "Create API key". No credit card is required for the free tier.

### 2. Install dependencies
```bash
cd DynamicAIChatbot
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add your API key
```bash
cp .env.example .env
```
Open `.env` and paste your key:
```
GEMINI_API_KEY=your_actual_key_here
```
`.env` is in `.gitignore`, so it will never get committed or shared by accident.

### 4. Run the app
```bash
python server.py
```
or, to auto-open the browser:
```bash
python run.py
```

### 5. Use it
Open **http://127.0.0.1:5000** and start chatting. Try the Analytics and
Settings tabs in the sidebar/mobile nav.

## Notes on the version your instructor shared
The files your instructor gave had the Gemini API key **typed directly into
the code** (`server.py`, `test_api.py`, and the notebook). That's a real,
working key sitting in plain text — anyone who sees those files can use it
on your instructor's quota. It's worth quietly letting them know so they can
revoke/rotate it in Google AI Studio. This rebuilt version reads the key from
`.env` instead, so it never has to live inside a `.py` or `.js` file.

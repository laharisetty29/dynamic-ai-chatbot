"""
Dynamic AI Chatbot - Flask backend
Serves the chat UI and proxies messages to Google Gemini.

The frontend never sees the API key. It only talks to our own
'/chat' route; this file is the only place the key is used.
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import requests
import os

# Load variables from a local .env file (never commit this file)
load_dotenv()

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)

GEMINI_MODEL = os.environ.get('GEMINI_MODEL', 'gemini-1.5-flash')
GEMINI_API_URL = f'https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent'
API_KEY = os.environ.get('GEMINI_API_KEY')

# Very small in-memory context store: {session_id: [ {role, text}, ... ]}
# Good enough for a class project; swap for Redis/DB for production use.
conversation_store = {}
MAX_TURNS_REMEMBERED = 6


@app.route('/')
def home():
    return send_from_directory('static', 'index.html')


@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('static', filename)


@app.route('/chat', methods=['POST'])
def chat():
    if not API_KEY:
        return jsonify({
            'reply': 'Server is missing GEMINI_API_KEY. Add it to a .env file and restart the server.'
        }), 500

    try:
        data = request.get_json(force=True) or {}
        user_message = (data.get('message') or '').strip()
        session_id = data.get('session_id', 'default')

        if not user_message:
            return jsonify({'reply': 'Please enter a message.'})

        # Build simple contextual memory: last few turns for this session
        history = conversation_store.get(session_id, [])
        contents = []
        for turn in history[-MAX_TURNS_REMEMBERED:]:
            contents.append({
                'role': turn['role'],
                'parts': [{'text': turn['text']}]
            })
        contents.append({'role': 'user', 'parts': [{'text': user_message}]})

        gemini_payload = {
            'contents': contents,
            'generationConfig': {
                'temperature': float(data.get('temperature', 0.7)),
                'topK': 40,
                'topP': 0.95,
                'maxOutputTokens': 1000,
            }
        }

        response = requests.post(
            f"{GEMINI_API_URL}?key={API_KEY}",
            json=gemini_payload,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )

        if response.status_code == 200:
            response_data = response.json()
            candidates = response_data.get('candidates') or []
            if candidates and candidates[0].get('content', {}).get('parts'):
                ai_reply = candidates[0]['content']['parts'][0]['text']

                # Save turn to memory
                history.append({'role': 'user', 'text': user_message})
                history.append({'role': 'model', 'text': ai_reply})
                conversation_store[session_id] = history[-(MAX_TURNS_REMEMBERED * 2):]

                return jsonify({'reply': ai_reply})
            return jsonify({'reply': 'Sorry, I received an empty response. Please try again.'})

        return jsonify({'reply': f'API Error: {response.status_code}. Please try again later.'})

    except requests.exceptions.Timeout:
        return jsonify({'reply': 'Request timed out. Please try again.'})
    except requests.exceptions.RequestException:
        return jsonify({'reply': 'Network error occurred. Please check your connection.'})
    except Exception as e:
        app.logger.exception("Unexpected error in /chat")
        return jsonify({'reply': 'An unexpected error occurred. Please try again.'})


@app.route('/reset', methods=['POST'])
def reset():
    """Clear stored conversation memory for a session."""
    session_id = (request.get_json(silent=True) or {}).get('session_id', 'default')
    conversation_store.pop(session_id, None)
    return jsonify({'status': 'cleared'})


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'File not found'}), 404


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)

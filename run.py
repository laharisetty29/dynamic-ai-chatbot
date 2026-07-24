"""
Convenience launcher: starts the Flask server and opens the browser.
"""

import sys
import time
import threading
import webbrowser
from server import app


def main():
    print("Starting Dynamic AI Chatbot...")
    print("Server: http://127.0.0.1:5000")

    def run_server():
        app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)

    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    time.sleep(2)
    try:
        webbrowser.open('http://127.0.0.1:5000')
    except Exception:
        pass

    print("Chatbot is running. Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        sys.exit(0)


if __name__ == "__main__":
    main()

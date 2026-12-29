from flask import Flask, request, jsonify
import requests

# Initialize Flask application
app = Flask(__name__)

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"


@app.route("/")
def home():
    return "Mini AI Assistant Backend is running!"


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        if not data or not isinstance(data.get("message"), str):
            return jsonify({"error": "Please provide a valid message."}), 400

        user_message = data["message"].strip()

        if not user_message:
            return jsonify({"error": "Message cannot be empty."}), 400

        if len(user_message) > 10000:
            return jsonify({"error": "Message is too long."}), 400

        # Send message to local Ollama model
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": user_message
                    }
                ],
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        assistant_reply = result["message"]["content"]

        return jsonify({
            "reply": assistant_reply
        })

    except requests.exceptions.Timeout:
        return jsonify({
            "error": "AI response timed out. Please try again."
        }), 504

    except requests.exceptions.RequestException:
        app.logger.exception("Ollama connection failed")
        return jsonify({
            "error": "Could not connect to Ollama. Make sure Ollama is running."
        }), 503

    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "Something went wrong."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)

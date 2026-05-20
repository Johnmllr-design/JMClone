import os
import uuid
from flask import Flask, request, jsonify, send_file
from memory import Memory
from llm import generate_response

app = Flask(__name__, static_folder="static", static_url_path="")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
memory = Memory()

# Load TTS once at startup to avoid per-request delay
try:
    from voice import speak
    TTS_AVAILABLE = True
except Exception as e:
    print(f"TTS unavailable: {e}")
    TTS_AVAILABLE = False


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_input = data.get("message", "").strip()
    if not user_input:
        return jsonify({"error": "empty message"}), 400

    relevant_memories = memory.search(user_input)
    response = generate_response(user_input=user_input, memories=relevant_memories)

    memory.add(f"User said: {user_input}")
    memory.add(f"Assistant replied: {response}")

    audio_id = None
    if TTS_AVAILABLE:
        try:
            audio_id = str(uuid.uuid4())
            audio_path = os.path.join(BASE_DIR, f"response_{audio_id}.wav")
            speak(response, audio_path)
        except Exception as e:
            print(f"TTS error: {e}")
            audio_id = None

    return jsonify({"response": response, "audio_id": audio_id})


@app.route("/audio/<audio_id>")
def audio(audio_id):
    # Sanitize to prevent path traversal
    safe_id = "".join(c for c in audio_id if c.isalnum() or c == "-")
    path = os.path.join(BASE_DIR, f"response_{safe_id}.wav")
    if not os.path.exists(path):
        return "not found", 404
    response = send_file(path, mimetype="audio/wav")
    os.remove(path)
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)

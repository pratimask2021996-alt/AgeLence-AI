from flask import Flask, request, jsonify, send_from_directory
from deepface import DeepFace
import cv2
import numpy as np
import os

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    if "image" not in request.files:
        return jsonify({"error": "No image was uploaded."}), 400

    uploaded = request.files["image"]
    if not uploaded.filename:
        return jsonify({"error": "Please select a photo."}), 400

    try:
        raw = uploaded.read()
        image = cv2.imdecode(np.frombuffer(raw, dtype=np.uint8), cv2.IMREAD_COLOR)
        if image is None:
            return jsonify({"error": "Could not read image. Try another photo."}), 400

        results = DeepFace.analyze(
            img_path=image,
            actions=["age"],
            detector_backend="opencv",
            enforce_detection=True
        )
        result = results[0] if isinstance(results, list) else results
        age = round(float(result["age"]))

        return jsonify({
            "success": True,
            "estimated_age": age,
            "message": "Analysis complete."
        })

    except ValueError:
        return jsonify({"success": False, "error": "No face detected. Use a clear face photo."}), 400
    except Exception as exc:
        print("Analysis error:", repr(exc))
        return jsonify({"success": False, "error": "AI analysis failed. Check the server setup and try again."}), 500

if __name__ == "__main__":
    # Local-only server. For mobile access from another device, configure host/network carefully.
    app.run(host="127.0.0.1", port=5000, debug=False)

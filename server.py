import os
import json
from flask import Flask, request, jsonify, send_from_directory
import joblib


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "ml", "outputs")
MODEL_PATH = os.path.join(BASE_DIR, "ml", "models", "graduation_timing_model.pkl")

app = Flask(__name__)


def load_artifacts():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model belum ada. Jalankan: python ml/train.py untuk training terlebih dahulu."
        )

    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"]
    features = bundle["features"]
    return model, features


MODEL, FEATURES = load_artifacts()


@app.get("/api/evaluation")
def evaluation():
    metrics_path = os.path.join(OUT_DIR, "metrics.json")
    if not os.path.exists(metrics_path):
        return jsonify({"error": "metrics.json belum tersedia. Jalankan training dulu."}), 404

    with open(metrics_path, "r", encoding="utf-8") as f:
        metrics = json.load(f)

    return jsonify(metrics)


@app.get("/api/images/confusion_matrix")
def confusion_matrix_img():
    return send_from_directory(OUT_DIR, "confusion_matrix.png")


@app.get("/api/images/feature_importance")
def feature_importance_img():
    return send_from_directory(OUT_DIR, "feature_importance.png")


@app.post("/api/predict")
def predict():
    payload = request.get_json(force=True)

    # Expected: ipk, sks_total, sks_lulus, progress_skripsi, kehadiran_rata2
    missing = [k for k in FEATURES if k not in payload]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    try:
        x = [[
            float(payload["ipk"]),
            float(payload["sks_total"]),
            float(payload["progress_skripsi"]),
            float(payload["kehadiran_rata2"]),
            float(payload["sks_lulus"]),
        ]]
    except Exception:
        return jsonify({"error": "Invalid input types. Harus numerik."}), 400

    proba = MODEL.predict_proba(x)[0]
    # labels [0,1]
    p_tidak = float(proba[0])
    p_tepat = float(proba[1])

    pred = int(MODEL.predict(x)[0])
    label = "Tepat Waktu" if pred == 1 else "Tidak Tepat Waktu"
    confidence = max(p_tidak, p_tepat)

    return jsonify(
        {
            "prediction": pred,
            "label": label,
            "confidence": confidence,
            "probabilities": {"tidak": p_tidak, "tepat": p_tepat},
        }
    )


@app.get("/")
def index():
    # Serves existing HTML file for convenience
    return send_from_directory(BASE_DIR, "aichatbot.html.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)


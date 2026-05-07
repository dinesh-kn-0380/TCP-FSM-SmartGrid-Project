from flask import Flask, render_template, jsonify
import joblib
import numpy as np
import os
import traceback
from simulator import simulate_sessions
from features import extract_features

app = Flask(__name__)

MODEL_PATH = "models/tcp_fsm_model.pkl"

# Try to load model; if missing or error, fall back to rule-based predictions
model = None
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print("[INFO] ML model loaded from", MODEL_PATH)
    else:
        print("[WARN] Model file not found at", MODEL_PATH, "- using rule-based fallback.")
except Exception as e:
    print("[ERROR] Failed to load model:", e)
    traceback.print_exc()
    model = None

# Use modules: simulator.py and features.py

# Routes
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/simulate")
def simulate():
    try:
        # default 10 sessions; you can pass ?n=5 in URL
        import flask
        n = int(flask.request.args.get("n", 10))
        sessions, labels, categories = simulate_sessions(num_samples=n)
        print(f"[DEBUG] Generated {len(categories)} categories: {categories[:5]}...")
        X = extract_features(sessions)

        results = []
        # If model available, use it; else use rule: handshake_completed => Normal else Abnormal
        preds = None
        try:
            if model is not None:
                preds = model.predict(X)
            else:
                preds = np.array([1 if x[5]==1 else 0 for x in X])
        except Exception as e:
            print("[ERROR] Model predict failed, falling back to rule. Exception:", e)
            traceback.print_exc()
            preds = np.array([1 if x[5]==1 else 0 for x in X])

        normal_count = int((preds == 1).sum())
        abnormal_count = int((preds == 0).sum())

        for i, sess in enumerate(sessions):
            events = " → ".join([pkt["event"] for pkt in sess])
            predicted = "Normal" if int(preds[i]) == 1 else "Abnormal"
            actual = "Normal" if labels[i] == 1 else "Abnormal"
            results.append({
                "session_id": i+1,
                "flow": sess[0]["flow"],
                "events": events,
                "predicted": predicted,
                "actual": actual,
                "category": categories[i]
            })

        return jsonify({
            "results": results,
            "normal_count": normal_count,
            "abnormal_count": abnormal_count
        })
    except Exception as e:
        print("[ERROR] /simulate exception:", e)
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # debug logs to console
    print("[INFO] Starting Flask app. Visit http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)

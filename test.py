import joblib
from simulator import simulate_sessions
from features import extract_features
from sklearn.metrics import accuracy_score, classification_report

# Load model
model = joblib.load("models/tcp_fsm_model.pkl")
print("[INFO] Model loaded successfully.")

# Simulate test sessions
sessions, labels = simulate_sessions(num_samples=20)

X, y = extract_features(sessions, labels)
preds = model.predict(X)

# Show results
print("\n=== TEST RESULTS ===")
for i, p in enumerate(preds):
    predicted_status = "Normal Handshake" if p==1 else "Abnormal Handshake"
    actual_status = "Normal Handshake" if labels[i]==1 else "Abnormal Handshake"
    print(f"Session {i+1}: Predicted={predicted_status}, Actual={actual_status}")

# Accuracy and metrics
print(f"\n✅ Accuracy: {accuracy_score(y, preds)*100:.2f}%")
print("\nClassification Report:")
print(classification_report(y, preds, target_names=["Abnormal","Normal"]))

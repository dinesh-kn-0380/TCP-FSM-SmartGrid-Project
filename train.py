from simulator import simulate_sessions
from features import extract_features
from utils import save_model
from sklearn.ensemble import RandomForestClassifier

# Simulate training data
sessions, labels, _ = simulate_sessions(num_samples=500)

# Extract features
X, y = extract_features(sessions, labels)

# Train Random Forest
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X, y)

# Save model
save_model(clf, "models/tcp_fsm_model.pkl")
print("[INFO] Model trained and saved to models/tcp_fsm_model.pkl")

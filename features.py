import numpy as np

STATE_MAP = {"CLOSED": 0, "SYN_SENT": 1, "ESTABLISHED": 2, "FIN_WAIT": 3}

def extract_features(sessions, labels=None):
    """
    Convert session logs to numerical features for ML.
    Returns:
        X: Feature matrix
        y: Labels (if labels provided)
    """
    X = []

    for logs in sessions:
        events = [pkt["event"] for pkt in logs]
        num_SYN = events.count("SYN")
        num_SYN_ACK = events.count("SYN-ACK")
        num_ACK = events.count("ACK")
        num_FIN = events.count("FIN")
        num_events = len(logs)
        handshake_completed = int("ACK" in events)
        
        # Add final state feature (fs)
        final_state = "ESTABLISHED" if handshake_completed else "SYN_SENT"
        fs = STATE_MAP.get(final_state, 0)

        features = [num_SYN, num_SYN_ACK, num_ACK, num_FIN, num_events, handshake_completed, fs]
        X.append(features)

    X_np = np.array(X, dtype=np.float32)
    
    if labels is not None:
        return X_np, np.array(labels, dtype=np.int64)
    return X_np

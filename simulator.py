import random
from fsm import TCPFSM

def format_flow(src, sport, dst, dport):
    return f"{src}:{sport}->{dst}:{dport}"

def simulate_sessions(num_samples=20):
    """
    Simulate TCP handshake sessions (normal, incomplete, malicious)
    Returns:
        sessions: list of session logs
        labels: list of 0/1 labels (1=normal, 0=abnormal)
    """
    sessions = []
    labels = []
    categories = []

    for _ in range(num_samples):
        src_ip = f"192.168.0.{random.randint(1,254)}"
        dst_ip = f"10.0.0.{random.randint(1,254)}"
        sport = random.randint(1024,65535)
        dport = 80
        flow = format_flow(src_ip, sport, dst_ip, dport)

        session_type = random.choices(
            ["normal", "incomplete", "malicious"],
            weights=[0.6, 0.2, 0.2],
            k=1
        )[0]

        logs = []
        fsm = TCPFSM()

        if session_type == "normal":
            logs.append({"flow": flow, "event": "SYN"})
            fsm.on_event("SYN")
            logs.append({"flow": flow, "event": "SYN-ACK"})
            fsm.on_event("SYN-ACK")
            logs.append({"flow": flow, "event": "ACK"})
            fsm.on_event("ACK")
            labels.append(1)
            categories.append("Healthy Handshake")
        elif session_type == "incomplete":
            logs.append({"flow": flow, "event": "SYN"})
            fsm.on_event("SYN")
            labels.append(0)
            categories.append("Half-Open Connection")
        else:  # malicious
            for _ in range(random.randint(2, 5)):
                logs.append({"flow": flow, "event": "SYN"})
                fsm.on_event("SYN")
            labels.append(0)
            categories.append("SYN Flood Attack")

        sessions.append(logs)

    return sessions, labels, categories

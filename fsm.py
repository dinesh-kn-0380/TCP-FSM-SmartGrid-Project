class TCPFSM:
    def __init__(self):
        self.state = "CLOSED"

    def on_event(self, event):
        """
        Process TCP events and move FSM state accordingly.
        """
        if self.state == "CLOSED":
            if event == "SYN":
                self.state = "SYN_SENT"
        elif self.state == "SYN_SENT":
            if event == "SYN-ACK":
                self.state = "ESTABLISHED"
        elif self.state == "ESTABLISHED":
            if event == "FIN":
                self.state = "FIN_WAIT"
        elif self.state == "FIN_WAIT":
            if event == "FIN-ACK":
                self.state = "CLOSED"

    def get_state(self):
        return self.state

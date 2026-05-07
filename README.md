# 🌐 TCP FSM SmartGrid Project

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A Flask web application that simulates TCP handshake sessions (normal, incomplete, and malicious) and uses a trained Machine Learning classifier to predict whether each session is **Normal** or **Abnormal**. Perfect for Smart Grid network monitoring, cybersecurity education, and teaching TCP state-machine behavior.

## 🚀 Features

- **🔄 TCP Finite-State Machine**: Complete implementation of TCP handshake states (`CLOSED → SYN_SENT → ESTABLISHED → ...`)
- **🎲 Session Simulator**: Generates realistic normal (SYN → SYN-ACK → ACK), incomplete, and malicious patterns
- **🤖 ML Classifier**: Random Forest model trained on 6 handshake-derived features
- **📊 Web Dashboard**: Interactive interface to run simulations and visualize predictions with real-time charts
- **🔍 Real-time Analysis**: Instant classification of TCP sessions with detailed event flows
- **📈 Analytics**: Summary statistics showing normal vs abnormal session counts

## 📁 Project Structure

```
TCP-FSM-SmartGrid-Project/
├── app.py              # Flask app and /simulate API
├── fsm.py              # TCP FSM (CLOSED → SYN_SENT → ESTABLISHED → …)
├── simulator.py        # Simulates sessions and labels
├── features.py         # Feature extraction for ML and API
├── utils.py            # Model save/load helpers
├── train.py            # Train and save the classifier
├── test.py             # Evaluate the trained model
├── tcp_fsm             # GraphViz DOT description of TCP FSM
├── models/             # Trained model (created by train.py)
│   └── tcp_fsm_model.pkl
├── templates/
│   └── index.html      # Web dashboard UI
├── static/
│   ├── style.css       # Dashboard styling
│   └── script.js       # Frontend logic
└── requirements.txt    # Python dependencies
```

## 🛠️ Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

### Setup Steps

1. **Clone the repository**

   ```bash
   git clone https://github.com/DINESHKUMAR-Ndot/TCP-FSM-SmartGrid-Project.git
   cd TCP-FSM-SmartGrid-Project
   ```

2. **Create a virtual environment** (recommended)

   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Train the ML model** (generates `models/tcp_fsm_model.pkl`)

   ```bash
   python train.py
   ```

   This will create a Random Forest classifier trained on simulated TCP session data.

## 🎯 Usage

### Running the Web Application

Start the Flask development server:

```bash
python app.py
```

Then open your browser and navigate to:
```
http://127.0.0.1:5000
```

You'll see an interactive dashboard where you can:
- **Simulate sessions**: Choose the number of TCP sessions to generate
- **View results**: See predicted vs actual classifications
- **Analyze patterns**: Review detailed event flows for each session
- **Monitor statistics**: Track normal vs abnormal session counts

### Running Tests

Evaluate the trained model without starting the server:

```bash
python test.py
```

This will output classification metrics including accuracy, precision, recall, and F1-score.

## 🔌 API Documentation

### Endpoints

#### `GET /`
Serves the main dashboard interface.

**Response**: HTML page

---

#### `GET /simulate?n=<count>`
Runs `<count>` simulated TCP sessions and returns classification results.

**Parameters**:
- `n` (optional): Number of sessions to simulate (default: 10)

**Response**: JSON
```json
{
  "results": [
    {
      "session_id": 1,
      "flow": "→",
      "events": "SYN_SENT → SYN_RCVD → ESTABLISHED",
      "predicted": "Normal",
      "actual": "Normal"
    }
  ],
  "normal_count": 8,
  "abnormal_count": 2
}
```

**Example**:
```bash
curl "http://127.0.0.1:5000/simulate?n=20"
```

## 🧠 Machine Learning Model

### Features

The classifier uses 6 features extracted from each TCP session:

1. **SYN sent** (binary)
2. **SYN-ACK received** (binary)
3. **ACK sent** (binary)
4. **Number of packets** (count)
5. **Session duration** (milliseconds)
6. **Handshake completed** (binary)

### Algorithm

- **Model**: Random Forest Classifier
- **Training Data**: Generated simulations with labeled normal/abnormal patterns
- **Fallback**: If model is unavailable, uses rule-based classification (handshake completed ⇒ Normal)

### Training

```bash
python train.py
```

The model is saved to `models/tcp_fsm_model.pkl` using joblib serialization.

## 📊 TCP State Machine Visualization

The project includes a GraphViz DOT file (`tcp_fsm`) that describes the TCP state machine.

To generate a visual diagram (requires [GraphViz](https://graphviz.org) installed):

```bash
dot -Tpng tcp_fsm -o tcp_fsm.png
```

## 🔐 Smart Grid Application

This project is particularly useful for:

- **Network Anomaly Detection**: Identify suspicious TCP connection patterns
- **Smart Grid Security**: Monitor communication between grid components
- **Educational Purposes**: Teach TCP protocol and state machine concepts
- **Cybersecurity Training**: Demonstrate attack patterns and detection methods
- **Research**: Prototype for ML-based network intrusion detection systems

## 🧪 Testing & Validation

Run the test suite to evaluate model performance:

```bash
python test.py
```

Expected output includes:
- Classification accuracy
- Confusion matrix
- Precision, recall, and F1-score for both classes
- Sample predictions

## 📝 Configuration

### Model Path

The model path is configured in `app.py`:
```python
MODEL_PATH = os.path.join(os.path.dirname(__file__), "models", "tcp_fsm_model.pkl")
```

### Server Settings

Modify server settings in `app.py`:
```python
app.run(host="127.0.0.1", port=5000, debug=True)
```

⚠️ **Warning**: The development server should not be used in production. Use a production WSGI server like Gunicorn or uWSGI instead.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add YourFeature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - feel free to use it for learning and projects.

## 👤 Author

**DINESHKUMAR N**
- GitHub: [@DINESHKUMAR-Ndot](https://github.com/DINESHKUMAR-Ndot)

## 🙏 Acknowledgments

- TCP protocol specifications from RFC 793
- Smart Grid security research community
- Flask and scikit-learn documentation
- Network security best practices

## 📧 Contact

For questions, issues, or suggestions, please open an issue on GitHub or contact the repository owner.

---

**⭐ If you find this project useful, please consider giving it a star!**

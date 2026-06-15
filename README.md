# Password Strength Analyzer and Secure Password Generation System

A premium, interactive cybersecurity web application designed to analyze password vulnerability, estimate cryptographic strength, and generate secure random credentials. Built with a Flask backend and a modern glassmorphic dashboard frontend.

---

## 🚀 Key Features

*   **Real-time Password Strength Meter**: Evaluates passwords as you type and assigns a score (0 to 10) and category (Very Weak to Very Strong).
*   **Cryptographic Entropy Calculator**: Computes password complexity in bits ($E = L \times \log_2(R)$) using the unique character pools present.
*   **Sequential and Keyboard Pattern Safeguards**: Scans for repeating characters, numerical/alphabetical runs (e.g. `123`, `abc`), and keyboard walk patterns (e.g. `qwerty`).
*   **Dictionary Check**: Compares entries against a built-in collection of top common passwords (e.g. `admin`, `letmein`).
*   **Crack-Time Estimator**: Calculates the estimated duration needed to break the password via online throttled attacks and offline GPU cluster attempts.
*   **Secure Password Generator**: Employs Python's cryptographically secure `secrets` module to generate random credentials. Features a matrix-style text reveal animation.
*   **Privacy First (No Database)**: Passwords are analyzed purely in-memory and immediately discarded. Nothing is logged or stored.

---

## 🛠️ Technology Stack

*   **Frontend**: HTML5, CSS3 (Vanilla Custom Properties & Responsive Flex/Grid), JavaScript (ES6+ with Debounced fetch inputs).
*   **Backend**: Python Flask.
*   **Icons**: FontAwesome SVG vectors.
*   **Fonts**: Google Fonts (Inter, Fira Code).

---

## 📁 Project Structure

```
Password-Strength-Analyzer/
│
├── app.py                     # Main Flask Application
├── requirements.txt           # Python dependency declarations
├── README.md                  # Comprehensive Documentation
│
├── analyzer/                  # Core logic package
│   ├── password_checker.py    # Strength rules, scoring, and crack estimation
│   ├── password_generator.py  # Secure generator via secrets module
│   └── entropy_calculator.py  # Shannon and pool entropy computations
│
├── templates/
│   └── index.html             # Sleek dashboard markup
│
└── static/
    ├── style.css              # Cyberpunk glassmorphism layout stylesheets
    └── script.js              # Real-time state bindings, debouncing, animations
```

---

## ⚙️ Installation & Running Instructions

### Prerequisites
Make sure you have **Python 3.8+** installed on your system.

### Step 1: Install Dependencies
Open your command terminal, navigate to the project root folder, and run:
```bash
pip install -r requirements.txt
```

### Step 2: Launch the Flask Server
Run the python script:
```bash
python app.py
```

### Step 3: Access the Web Dashboard
Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 🧠 Cybersecurity Concepts Covered

### 1. Password Entropy
Entropy measures the unpredictability of a password. The mathematical formula is:
$$E = L \times \log_2(R)$$
Where:
*   $L$ = Length of the password.
*   $R$ = Size of the character pool (alphabet size).
    *   Lowercase only: $R = 26$
    *   Alphanumeric: $R = 26 + 26 + 10 = 62$
    *   Full Set (inc. symbols): $R = 26 + 26 + 10 + 33 = 95$

A password with $> 60$ bits of entropy is generally considered secure against standard modern brute-force techniques.

### 2. Brute-Force vs. Dictionary Attacks
*   **Brute-Force**: Testing every possible combination of letters, numbers, and symbols. This tool simulates crack times under both throttled online conditions (100 guesses/sec) and offline local hardware conditions (10 billion guesses/sec).
*   **Dictionary Attack**: Using wordlists from previous leaks or dictionaries. The analyzer checks for these directly using standard common databases.

### 3. Passphrase Security
The project highlights the NIST (National Institute of Standards and Technology) standard: **length is more important than raw character complexity**. Longer passphrases have massive entropy growth compared to short complex passwords.

---

## 🔒 Security Policy
This project executes purely local processes:
1. Passwords are sent over local API posts to local memory structures.
2. No database or files write your inputs.
3. Once the analysis function returns, the garbage collector wipes the string reference from memory.

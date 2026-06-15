from flask import Flask, render_template, request, jsonify

# Import our custom modules
from analyzer.password_checker import analyze_password
from analyzer.password_generator import generate_secure_password

app = Flask(__name__, 
            static_folder="static", 
            template_folder="templates")


@app.route("/")
def index():
    """Renders the dashboard UI."""
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    POST API to analyze password strength.
    Input JSON: { "password": "example" }
    """
    data = request.get_json() or {}
    password = data.get("password", "")
    
    # Analyze the password in-memory (no storage, no logs)
    result = analyze_password(password)
    
    return jsonify(result)

@app.route("/generate", methods=["POST"])
def generate():
    """
    POST API to generate a secure password.
    Input JSON: 
    {
        "length": 16,
        "uppercase": true,
        "lowercase": true,
        "numbers": true,
        "symbols": true
    }
    """
    data = request.get_json() or {}
    length = int(data.get("length", 12))
    include_upper = bool(data.get("uppercase", True))
    include_lower = bool(data.get("lowercase", True))
    include_numbers = bool(data.get("numbers", True))
    include_symbols = bool(data.get("symbols", True))
    
    # Generate password in-memory (no logs, no databases)
    password = generate_secure_password(
        length=length,
        include_upper=include_upper,
        include_lower=include_lower,
        include_numbers=include_numbers,
        include_symbols=include_symbols
    )
    
    return jsonify({"password": password})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

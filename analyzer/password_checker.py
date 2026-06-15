import re
from analyzer.entropy_calculator import calculate_entropy

# Curated list of common passwords (top 120 common passwords)
COMMON_PASSWORDS = {
    "123456", "password", "123456789", "12345678", "12345", "1234567", "1234567890",
    "letmein", "qwerty", "1234567890", "111111", "welcome", "123123", "secret",
    "monkey", "admin", "charlie", "password123", "sunshine", "iloveyou", "princess",
    "daniel", "shadow", "master", "championship", "football", "soccer", "rookie",
    "cookie", "jessica", "charlotte", "monkey1", "letmeout", "dragon", "superman",
    "batman", "killer", "shadow1", "hunter", "soccer1", "football1", "starwars",
    "justin", "jordan", "nicole", "orange", "yellow", "purple", "green", "blue",
    "black", "white", "silver", "gold", "trustnoone", "changeit", "password1",
    "administrator", "user", "root", "oracle", "mysql", "test", "testing", "login",
    "pass", "key", "token", "auth", "abcdef", "abcdefg", "abcdefgh", "qwertyuiop",
    "asdfghjkl", "zxcvbnm", "keyboard", "security", "hacking", "cyber", "hacker",
    "pentest", "network", "firewall", "systems", "crypto", "database", "server",
    "1234qwer", "qwer1234", "asdf1234", "12345abc", "abc12345", "computer", "system",
    "windows", "linux", "macos", "android", "iphone", "google", "apple", "microsoft",
    "netflix", "youtube", "facebook", "instagram", "twitter", "linkedin", "reddit"
}

def has_sequential_letters(password: str) -> bool:
    """Detects sequential alphabetical letters of length 3 or more (e.g. abc, xyz, cba)"""
    password_lower = password.lower()
    count_forward = 1
    count_backward = 1
    for i in range(1, len(password_lower)):
        c1 = password_lower[i-1]
        c2 = password_lower[i]
        if c1.isalpha() and c2.isalpha():
            diff = ord(c2) - ord(c1)
            if diff == 1:
                count_forward += 1
                count_backward = 1
                if count_forward >= 3:
                    return True
            elif diff == -1:
                count_backward += 1
                count_forward = 1
                if count_backward >= 3:
                    return True
            else:
                count_forward = 1
                count_backward = 1
        else:
            count_forward = 1
            count_backward = 1
    return False

def has_sequential_numbers(password: str) -> bool:
    """Detects sequential numbers of length 3 or more (e.g. 123, 789, 321)"""
    count_forward = 1
    count_backward = 1
    for i in range(1, len(password)):
        c1 = password[i-1]
        c2 = password[i]
        if c1.isdigit() and c2.isdigit():
            diff = int(c2) - int(c1)
            if diff == 1:
                count_forward += 1
                count_backward = 1
                if count_forward >= 3:
                    return True
            elif diff == -1:
                count_backward += 1
                count_forward = 1
                if count_backward >= 3:
                    return True
            else:
                count_forward = 1
                count_backward = 1
        else:
            count_forward = 1
            count_backward = 1
    return False

def has_keyboard_patterns(password: str) -> bool:
    """Detects keyboard walk patterns of length 3 or more (e.g. qwe, asd, zxc, ewq)"""
    password_lower = password.lower()
    keyboard_rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
    for row in keyboard_rows:
        for i in range(len(row) - 2):
            seq = row[i:i+3]
            if seq in password_lower or seq[::-1] in password_lower:
                return True
    return False

def has_repeated_characters(password: str) -> bool:
    """Detects repeating consecutive characters of length 3 or more (e.g. aaa, 111)"""
    return bool(re.search(r'(.)\1{2,}', password))

def analyze_password(password: str) -> dict:
    """
    Main evaluation routine. Computes strength scores, performs pattern matching,
    detects vulnerabilities, and issues security tips.
    
    Returns:
        dict: Analysis results matching specified format.
    """
    if not password:
        return {
            "score": 0,
            "strength": "Very Weak",
            "entropy": 0.0,
            "entropy_level": "Low",
            "checks": {
                "length": False,
                "uppercase": False,
                "lowercase": False,
                "numbers": False,
                "symbols": False,
                "common_password": False
            },
            "pattern_vulnerabilities": {
                "sequential_letters": False,
                "sequential_numbers": False,
                "keyboard_patterns": False,
                "repeated_characters": False
            },
            "suggestions": ["Enter a password to begin analysis."]
        }
        
    length = len(password)
    
    # Character Checks
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    symbols_list = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    has_symbol = any((c in symbols_list or not c.isalnum()) for c in password)
    
    # Pattern & Common Password checks
    is_common = password.lower() in COMMON_PASSWORDS
    seq_letters = has_sequential_letters(password)
    seq_numbers = has_sequential_numbers(password)
    kbd_patterns = has_keyboard_patterns(password)
    rep_chars = has_repeated_characters(password)
    
    has_patterns = seq_letters or seq_numbers or kbd_patterns or rep_chars
    
    # Scoring System (0 to 10 scale)
    score = 0
    
    # 1. Length rule
    if length > 12:
        score += 2
    elif length >= 8:
        score += 1
        
    # 2. Character type rules
    if has_lower:
        score += 1
    if has_upper:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 2
        
    # 3. Security Improvements
    if not is_common:
        score += 2
    if not has_patterns:
        score += 1
        
    # Determine Rating/Strength Level
    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    elif score <= 8:
        strength = "Strong"
    else:
        strength = "Very Strong"
        
    # Entropy
    entropy, entropy_level = calculate_entropy(password)
    
    # Compile Suggestions
    suggestions = []
    if length < 12:
        suggestions.append("Increase password length above 12 characters.")
    if not has_upper:
        suggestions.append("Add uppercase letters (A-Z).")
    if not has_lower:
        suggestions.append("Add lowercase letters (a-z).")
    if not has_digit:
        suggestions.append("Add numbers (0-9).")
    if not has_symbol:
        suggestions.append("Add special characters like @#$%.")
    if is_common:
        suggestions.append("Avoid commonly used passwords.")
    if rep_chars:
        suggestions.append("Avoid repeating sequences of characters (e.g., 'aaa').")
    if seq_letters or seq_numbers:
        suggestions.append("Avoid sequential character series (e.g., 'abc', '123').")
    if kbd_patterns:
        suggestions.append("Avoid keyboard walk patterns (e.g., 'qwerty').")
        
    # Default message if password is perfect
    if score == 10 and not suggestions:
        suggestions.append("Excellent password! Keep it stored securely in a password manager.")
        
    return {
        "score": score,
        "strength": strength,
        "entropy": entropy,
        "entropy_level": entropy_level,
        "checks": {
            "length": length >= 8,
            "uppercase": has_upper,
            "lowercase": has_lower,
            "numbers": has_digit,
            "symbols": has_symbol,
            "common_password": is_common
        },
        "pattern_vulnerabilities": {
            "sequential_letters": seq_letters,
            "sequential_numbers": seq_numbers,
            "keyboard_patterns": kbd_patterns,
            "repeated_characters": rep_chars
        },
        "suggestions": suggestions
    }

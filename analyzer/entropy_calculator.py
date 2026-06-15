import math

def calculate_entropy(password: str) -> tuple[float, str]:
    """
    Calculates the Shannon/Pool entropy of a password.
    Formula: Entropy (E) = L * log2(R)
    where L = length of password, R = character pool size.
    
    Returns:
        tuple: (entropy_value, security_level)
    """
    length = len(password)
    if length == 0:
        return 0.0, "Low"
        
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False
    
    # Standard ASCII symbols list: !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    symbols = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    
    for char in password:
        if char.islower():
            has_lower = True
        elif char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        elif char in symbols or not char.isalnum():
            has_symbol = True
            
    # Calculate Pool Size (R)
    pool_size = 0
    if has_lower:
        pool_size += 26
    if has_upper:
        pool_size += 26
    if has_digit:
        pool_size += 10
    if has_symbol:
        pool_size += 33 # Standard special character count
        
    # Fallback to avoid log2(0) if characters don't fall into categories
    if pool_size == 0:
        pool_size = 26
        
    entropy = length * math.log2(pool_size)
    
    # Categorize security level based on entropy strength
    if entropy < 40:
        level = "Low"
    elif entropy < 60:
        level = "Medium"
    else:
        level = "High"
        
    return round(entropy, 2), level

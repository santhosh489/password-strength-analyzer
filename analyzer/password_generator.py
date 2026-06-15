import secrets
import string

def generate_secure_password(length: int = 12, 
                             include_upper: bool = True, 
                             include_lower: bool = True, 
                             include_numbers: bool = True, 
                             include_symbols: bool = True) -> str:
    """
    Generates a cryptographically secure random password based on criteria.
    Uses the secrets module for secure random selection.
    
    Returns:
        str: The generated password
    """
    # Enforce safe bounds
    length = max(8, min(64, length))
    
    # Map pools
    pools = []
    guaranteed = []
    
    if include_lower:
        pools.append(string.ascii_lowercase)
        guaranteed.append(secrets.choice(string.ascii_lowercase))
    if include_upper:
        pools.append(string.ascii_uppercase)
        guaranteed.append(secrets.choice(string.ascii_uppercase))
    if include_numbers:
        pools.append(string.digits)
        guaranteed.append(secrets.choice(string.digits))
    if include_symbols:
        symbol_pool = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        pools.append(symbol_pool)
        guaranteed.append(secrets.choice(symbol_pool))
        
    # If no options are selected, default to lower + upper
    if not pools:
        pools.append(string.ascii_lowercase)
        pools.append(string.ascii_uppercase)
        guaranteed.append(secrets.choice(string.ascii_lowercase))
        guaranteed.append(secrets.choice(string.ascii_uppercase))
        
    # Combine pools for remaining characters
    combined_pool = "".join(pools)
    
    # Calculate how many extra characters are needed
    extra_needed = length - len(guaranteed)
    
    if extra_needed > 0:
        # Securely select the remaining characters
        remaining = [secrets.choice(combined_pool) for _ in range(extra_needed)]
        password_chars = guaranteed + remaining
    else:
        # If the requested length is smaller than the number of guaranteed types (e.g. length 3 but selected all 4)
        # Just select from the combined pool directly up to length
        password_chars = [secrets.choice(combined_pool) for _ in range(length)]
        
    # Shuffle the resulting characters using secrets to prevent predictable placement
    sr = secrets.SystemRandom()
    sr.shuffle(password_chars)
    
    return "".join(password_chars)

import math
import re

def calculate_entropy(password):
    if not password:
        return 0
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"[0-9]", password): pool += 10
    if re.search(r"[!@#$%^&*]", password): pool += 10

    entropy = len(password) * math.log2(pool if pool else 1)
    return round(entropy, 2)

def strength_level(entropy):
    if entropy < 28:
        return "Weak"
    elif entropy < 50:
        return "Moderate"
    else:
        return "Strong"
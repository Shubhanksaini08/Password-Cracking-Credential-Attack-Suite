from modules.dictionary_generator import generate_wordlist
from modules.hash_handler import hash_password
from modules.brute_force import brute_force_attack
from modules.analyzer import calculate_entropy, strength_level
from modules.report import generate_report

# Sample users (username:password)
users = {
    "admin": "admin123",
    "user1": "hello123"
}

# Convert to hashes
hashed_users = {u: hash_password(p) for u, p in users.items()}

# Dictionary words
base_words = ["admin", "user", "test", "hello"]
wordlist = generate_wordlist(base_words)

results = {}

for user, target_hash in hashed_users.items():
    cracked = None

    # Dictionary attack
    for word in wordlist:
        if hash_password(word) == target_hash:
            cracked = word
            break

    # Brute force if not found
    if not cracked:
        cracked = brute_force_attack(target_hash, hash_password)

    entropy = calculate_entropy(cracked) if cracked else 0
    strength = strength_level(entropy)

    results[user] = {
        "password": cracked,
        "entropy": entropy,
        "strength": strength
    }

# Generate report
generate_report(results)

print("✅ Attack Completed. Check outputs/report.txt")
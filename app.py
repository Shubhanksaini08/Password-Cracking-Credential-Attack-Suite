from flask import Flask, render_template, request
from modules.dictionary_generator import generate_wordlist
from modules.hash_handler import hash_password
from modules.brute_force import brute_force_attack
from modules.analyzer import calculate_entropy, strength_level

app = Flask(__name__)
app = Flask(__name__, static_folder='static', template_folder='templates')

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        password = request.form.get("password")

        # Hash target
        target_hash = hash_password(password)

        # Generate dictionary
        wordlist = generate_wordlist([password[:3], "admin", "test"])

        cracked = None

        # Dictionary attack
        for word in wordlist:
            if hash_password(word) == target_hash:
                cracked = word
                break

        # Brute force fallback
        if not cracked:
            cracked = brute_force_attack(target_hash, hash_password)

        if cracked:
            entropy = calculate_entropy(cracked)
            strength = strength_level(entropy)
        else:
            entropy = 0
            strength = "Not Found"

        result = {
            "original": password,
            "cracked": cracked,
            "entropy": entropy,
            "strength": strength
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)
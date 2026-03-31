def generate_report(results, filename="outputs/report.txt"):
    with open(filename, "w") as f:
        for user, data in results.items():
            f.write(f"User: {user}\n")
            f.write(f"Cracked Password: {data['password']}\n")
            f.write(f"Entropy: {data['entropy']}\n")
            f.write(f"Strength: {data['strength']}\n")
            f.write("-" * 40 + "\n")
import itertools

def generate_wordlist(base_words):
    wordlist = set()

    for word in base_words:
        wordlist.add(word)
        wordlist.add(word.lower())
        wordlist.add(word.upper())
        wordlist.add(word.capitalize())

        # Add common patterns
        wordlist.add(word + "123")
        wordlist.add(word + "@123")
        wordlist.add(word + "2024")

    return list(wordlist)
import itertools
import string

def brute_force_attack(target_hash, hash_function, max_length=4):
    chars = string.ascii_lowercase + string.digits

    for length in range(1, max_length + 1):
        for attempt in itertools.product(chars, repeat=length):
            password = ''.join(attempt)
            if hash_function(password) == target_hash:
                return password

    return None
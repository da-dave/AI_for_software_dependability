import random
import string

def generate_random_id(prefix, maxlen, domen=None):
    if domen:
        # Generate email
        while True:
            random_part = ''.join(random.choices(string.ascii_letters + string.digits, k=maxlen))
            email = f"{prefix}{random_part}@{domen}"
            # Simple check to avoid immediate duplicates in a small test, though not a true uniqueness check
            if email not in [generate_random_id(prefix, maxlen, domen) for _ in range(10)]:
                return email
    else:
        # Generate random string/numbers
        char_pool = string.ascii_letters + string.digits
        while True:
            random_string = ''.join(random.choices(char_pool, k=maxlen))
            result = f"{prefix}{random_string}"
            # Simple check to avoid immediate duplicates
            if result not in [generate_random_id(prefix, maxlen) for _ in range(10)]:
                return result
    return ""

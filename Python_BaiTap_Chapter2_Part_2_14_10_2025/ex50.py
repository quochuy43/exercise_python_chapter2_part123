import random

def generate_password():
    length = random.randint(7, 10)
    return ''.join(chr(random.randint(33, 126)) for _ in range(length))

print("Generated password:", generate_password())

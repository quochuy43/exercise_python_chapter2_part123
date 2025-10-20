text = input("Enter a string: ").lower()
cleaned = ''.join(c for c in text if c.isalnum())
print(f"'{text}' is{' ' if cleaned == cleaned[::-1] else ' not '}a palindrome")

char = input("Enter a letter: ").lower()
if char in 'aeiou':
    print(f"{char} is a vowel")
elif char == 'y':
    print("y can be both vowel and consonant")
else:
    print(f"{char} is a consonant")

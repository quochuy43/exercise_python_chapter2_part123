def format_list(items):
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    return f"{', '.join(items[:-1])} and {items[-1]}"

# Get input from user
words = []
while True:
    word = input("Enter a word (empty line to finish): ")
    if not word:
        break
    words.append(word)

print("Formatted list:", format_list(words))

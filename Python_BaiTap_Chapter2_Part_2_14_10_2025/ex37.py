words = []
seen = set()
while True:
    word = input("Enter a word (empty line to stop): ")
    if not word:
        break
    if word not in seen:
        seen.add(word)
        words.append(word)

print("\nUnique words in order:")
for word in words:
    print(word)

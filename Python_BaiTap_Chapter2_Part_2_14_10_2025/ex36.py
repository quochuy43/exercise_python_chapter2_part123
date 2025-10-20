numbers = []
while True:
    n = int(input("Enter a number (0 to stop): "))
    if n == 0:
        break
    numbers.append(n)
for n in sorted(numbers):
    print(n)

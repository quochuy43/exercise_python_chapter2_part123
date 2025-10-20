numbers = []
while True:
    try:
        num = input("Enter a number (empty line to stop): ")
        if not num:
            break
        numbers.append(int(num))
    except ValueError:
        continue

result = ([x for x in numbers if x < 0] + 
          [x for x in numbers if x == 0] + 
          [x for x in numbers if x > 0])
print("Sorted result:", ", ".join(map(str, result)))

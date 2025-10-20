numbers = list(map(int, input("Enter numbers separated by commas: ").split(',')))
odd_numbers = [n for n in numbers if n % 2 != 0]
print("Odd numbers:", ','.join(map(str, odd_numbers)))

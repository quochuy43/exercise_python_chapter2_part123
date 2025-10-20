def calculate_average(a, b, c):
    return (a + b + c) / 3

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
print(f"Average: {calculate_average(num1, num2, num3):.2f}")

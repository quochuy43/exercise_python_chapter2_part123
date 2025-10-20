def is_perfect(n):
    if n < 1:
        return False
    return sum(i for i in range(1, n) if n % i == 0) == n

print("Perfect numbers between 1 and 10000:")
for num in range(1, 10001):
    if is_perfect(num):
        print(num)

# exercise 20
x=int(input("Nhập số cần tính giai thừa:"))
def giaithua(x):
    for i in range(1, x):
        x *= i
    return x
print("Giai thừa của",x, "là:", giaithua(x))

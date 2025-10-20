# Bài 8: Tính diện tích tam giác đều theo định lý Heron
import math

canh = float(input("Nhập cạnh tam giác đều: "))

# Ba cạnh đều nhau
a = b = c = canh
p = (a + b + c) / 2
S = math.sqrt(p * (p - a) * (p - b) * (p - c))

print(f"Diện tích tam giác đều theo Heron: {S}")

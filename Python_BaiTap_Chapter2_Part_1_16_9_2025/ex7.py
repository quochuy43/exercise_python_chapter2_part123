# Bài 7: Tính diện tích tam giác với 3 cạnh và 3 góc (radian)
import math

a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))
A = float(input("Nhập góc A (radian): "))
B = float(input("Nhập góc B (radian): "))
C = float(input("Nhập góc C (radian): "))

# Công thức diện tích tam giác: S = 0.5 * a * b * sin(C)
S1 = 0.5 * a * b * math.sin(C)
S2 = 0.5 * b * c * math.sin(A)
S3 = 0.5 * c * a * math.sin(B)

print(f"Diện tích tam giác theo góc C: {S1}")
print(f"Diện tích tam giác theo góc A: {S2}")
print(f"Diện tích tam giác theo góc B: {S3}")

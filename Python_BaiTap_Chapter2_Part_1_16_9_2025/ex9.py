# Bài 9: So sánh kết quả diện tích tam giác đều giữa Bài 7 và Bài 8
import math

canh = float(input("Nhập cạnh tam giác đều: "))

# Bài 8: Diện tích theo Heron
a = b = c = canh
p = (a + b + c) / 2
S_heron = math.sqrt(p * (p - a) * (p - b) * (p - c))

# Bài 7: Diện tích theo công thức góc
A = B = C = math.pi / 3  # Góc tam giác đều (radian)
S_goc = 0.5 * a * b * math.sin(C)

print(f"Diện tích tam giác đều theo Heron (Bài 8): {S_heron}")
print(f"Diện tích tam giác đều theo công thức góc (Bài 7): {S_goc}")

if abs(S_heron - S_goc) < 1e-6:
    print("Hai kết quả bằng nhau (hoặc rất gần nhau). Hai cách tính đều chính xác cho tam giác đều.")
else:
    print("Hai kết quả khác nhau. Kiểm tra lại giá trị nhập hoặc công thức.")

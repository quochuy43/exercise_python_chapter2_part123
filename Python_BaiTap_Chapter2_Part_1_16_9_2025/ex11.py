# Bài 11: Tính diện tích cánh đồng theo mẫu Anh
length = float(input("Nhập chiều dài cánh đồng (m): "))
width = float(input("Nhập chiều rộng cánh đồng (m): "))
area_m2 = length * width
acre = area_m2 / 43560
print(f"Diện tích cánh đồng là: {acre:.4f} mẫu Anh")

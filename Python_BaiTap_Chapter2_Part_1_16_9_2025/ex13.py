# Bài 13: Tính tổng các số nguyên từ 1 đến n
n = int(input("Nhập số nguyên dương n: "))
if n > 0:
	total = n * (n + 1) // 2
	print(f"Tổng các số nguyên từ 1 đến {n} là: {total}")
else:
	print("Vui lòng nhập số nguyên dương!")

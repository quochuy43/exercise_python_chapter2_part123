# Bài 15: Tính năng lượng và chi phí đun nước
M = float(input("Nhập khối lượng nước (gram): "))
delta_T = float(input("Nhập sự thay đổi nhiệt độ ΔT (°C): "))
C = 4.186  # J/g.°C
Q = M * C * delta_T
print(f"Năng lượng cần thiết: {Q:.2f} Joules")

# Tính chi phí
joule_to_kwh = 2.777e-7
cost_per_kwh = 8.9  # cent
cost = Q * joule_to_kwh * cost_per_kwh
print(f"Chi phí đun nước: {cost:.4f} cent")

# Bài 16: Tính tốc độ cuối cùng khi vật chạm đất
height = float(input("Nhập chiều cao thả vật (m): "))
v_i = 0  # tốc độ ban đầu (m/s)
g = 9.8  # gia tốc trọng trường (m/s^2)
v_f = (v_i ** 2 + 2 * g * height) ** 0.5
print(f"Tốc độ khi chạm đất: {v_f:.2f} m/s")

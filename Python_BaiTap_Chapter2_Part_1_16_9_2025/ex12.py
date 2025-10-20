# Bài 12: Tính tổng chi phí bữa ăn (thuế, tiền boa, tiền ăn)
meal_cost = float(input("Nhập chi phí bữa ăn (VND): "))
tip = meal_cost * 0.18
tax = meal_cost * 0.05
total = meal_cost + tip + tax
print(f"Tiền bữa ăn: {meal_cost:.2f} VND")
print(f"Tiền thuế: {tax:.2f} VND")
print(f"Tiền boa: {tip:.2f} VND")
print(f"Tổng cộng: {total:.2f} VND")

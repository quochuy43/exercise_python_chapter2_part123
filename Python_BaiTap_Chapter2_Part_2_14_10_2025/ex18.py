# exercise 18
inpu = input("Nhập vào một chuỗi:")
dict = {"hoa": 0, "thuong": 0}
for char in inpu:
    if char.isupper():
        dict["hoa"] += 1
    elif char.islower():
        dict["thuong"] += 1
print(dict)

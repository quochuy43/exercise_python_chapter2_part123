# exercise 17
dict = {'chuso': 0, 'chucai': 0}
inputt = input("Nhập vào một chuỗi:")
for char in inputt:
    if char.isdigit():
        dict['chuso'] += 1
    elif char.isalpha():
        dict['chucai'] += 1
print(dict)
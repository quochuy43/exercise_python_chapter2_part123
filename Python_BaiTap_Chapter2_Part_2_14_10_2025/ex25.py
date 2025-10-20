# exercise 25
def tao_td(max):
    d = {}
    for i in range(1, max+1):
        d[i] = i**2
    return d

def print_item(d):
    for k in d.keys():
        print(k, ":", d[k])

def print_key(d):
    for k in d.keys():
        print(k)

def print_value(d):
    for v in d.values():
        print(v)


max = int(input("Nhập chỉ số Max:"))
TD = tao_td(max)
print("Các phần tử của từ điển là:")
print_item(TD)
print("Khóa các ph.tử của từ điển:")
print_key(TD)
print("Giá trị các ph.tử của từ điển:")
print_value(TD)

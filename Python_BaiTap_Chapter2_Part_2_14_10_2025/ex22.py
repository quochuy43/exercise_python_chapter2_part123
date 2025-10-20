# exercise 22
def list_bp():
    ds = list()
    for i in range(1, 20):
        ds.append(i**2)
    return ds
res = list_bp()
print(res[:5] + res[-5:])

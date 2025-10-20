# exercise 11
num_list = []
while True:
    num = input(" Enter a number (or 'done' to finish): ")
    if num.lower() == 'done':
        break
    value = float(num)
    num_list.append(value)
print("Average:", sum(num_list) / len(num_list))
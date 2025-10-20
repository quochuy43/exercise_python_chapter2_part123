def print_longer_string(s1, s2):
    if len(s1) > len(s2):
        print(s1)
    elif len(s2) > len(s1):
        print(s2)
    else:
        print(s1)
        print(s2)

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")
print_longer_string(str1, str2)

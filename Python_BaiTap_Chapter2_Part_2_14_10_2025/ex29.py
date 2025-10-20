s1, s2, s3 = sorted(map(float, input("Enter three sides: ").split()))
if s1 == s2 == s3:
    print("Equilateral triangle")
elif s1 == s2 or s2 == s3:
    print("Isosceles triangle")
else:
    print("Scalene triangle")

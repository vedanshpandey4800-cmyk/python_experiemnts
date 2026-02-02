a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    if a == b or a == c:
        print("Greatest number is", a, "(some numbers are equal)")
    else:
        print("Greatest number is", a)
elif b >= a and b >= c:
    if b == a or b == c:
        print("Greatest number is", b, "(some numbers are equal)")
    else:
        print("Greatest number is", b)
else:
    print("Greatest number is", c)
